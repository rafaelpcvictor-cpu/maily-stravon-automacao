import requests
from config.settings import (
    MAILY_API_KEY,
    MAILY_API_URL,
    MAILY_ENDPOINT_TICKETS,
    REQUEST_TIMEOUT,
    RETRY_ATTEMPTS,
    RETRY_DELAY
)
from src.logger import log_success, log_error, log_info
import time

class MailyClient:
    def __init__(self):
        self.api_key = MAILY_API_KEY
        self.base_url = MAILY_API_URL
        self.endpoint_tickets = MAILY_ENDPOINT_TICKETS
        self.timeout = REQUEST_TIMEOUT
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def get_open_tickets(self, with_alteracao=True):
        """Busca tickets abertos com 'alteração' no Maily"""
        url = f"{self.base_url}{self.endpoint_tickets}"
        params = {
            "status": "open",
            "limit": 100
        }

        for attempt in range(RETRY_ATTEMPTS):
            try:
                log_info(f"Buscando tickets abertos no Maily (tentativa {attempt + 1}/{RETRY_ATTEMPTS})")
                response = requests.get(
                    url,
                    headers=self.headers,
                    params=params,
                    timeout=self.timeout
                )

                if response.status_code == 200:
                    tickets = response.json().get("tickets", [])

                    if with_alteracao:
                        tickets = self._filter_alteracao_tickets(tickets)

                    log_success(f"Encontrados {len(tickets)} tickets com alteração")
                    return tickets

                elif response.status_code == 401:
                    log_error("Falha de autenticação - Verificar MAILY_API_KEY")
                    return []

                else:
                    log_error(f"Erro na API Maily - Status {response.status_code}", error=response.text)
                    if attempt < RETRY_ATTEMPTS - 1:
                        time.sleep(RETRY_DELAY)
                    continue

            except requests.Timeout:
                log_error(f"Timeout ao conectar no Maily (tentativa {attempt + 1})")
                if attempt < RETRY_ATTEMPTS - 1:
                    time.sleep(RETRY_DELAY)
                continue

            except requests.ConnectionError as e:
                log_error(f"Erro de conexão com Maily - {str(e)}")
                if attempt < RETRY_ATTEMPTS - 1:
                    time.sleep(RETRY_DELAY)
                continue

            except Exception as e:
                log_error(f"Erro inesperado - {str(e)}")
                return []

        log_error("Não conseguiu conectar com Maily após todas as tentativas")
        return []

    def _filter_alteracao_tickets(self, tickets):
        """Filtra apenas tickets que contenham 'alteração' no título ou descrição"""
        from config.settings import KEYWORDS_ALTERACAO

        filtered = []
        for ticket in tickets:
            subject = str(ticket.get("subject", "")).lower()
            body = str(ticket.get("body", "")).lower()

            if any(keyword in subject or keyword in body for keyword in KEYWORDS_ALTERACAO):
                filtered.append(ticket)

        return filtered

    def mark_ticket_processed(self, ticket_id):
        """Marca ticket como processado (adiciona label ou muda status)"""
        url = f"{self.base_url}{self.endpoint_tickets}/{ticket_id}"
        payload = {
            "status": "processed",
            "labels": ["stravon_processado"]
        }

        try:
            response = requests.patch(
                url,
                headers=self.headers,
                json=payload,
                timeout=self.timeout
            )

            if response.status_code in [200, 204]:
                log_success(f"Ticket {ticket_id} marcado como processado")
                return True
            else:
                log_error(f"Erro ao marcar ticket {ticket_id} como processado", status=response.status_code)
                return False

        except Exception as e:
            log_error(f"Erro ao marcar ticket {ticket_id} - {str(e)}")
            return False

    def test_connection(self):
        """Testa conexão com Maily API"""
        try:
            response = requests.get(
                f"{self.base_url}/health",
                headers=self.headers,
                timeout=self.timeout
            )

            if response.status_code == 200:
                log_success("Conexão com Maily OK")
                return True
            else:
                log_error(f"Maily respondeu com status {response.status_code}")
                return False

        except Exception as e:
            log_error(f"Não conseguiu conectar com Maily - {str(e)}")
            return False
