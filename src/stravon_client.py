import requests
from config.settings import (
    STRAVON_API_KEY,
    STRAVON_API_URL,
    STRAVON_ENDPOINT_ALTERACOES,
    REQUEST_TIMEOUT,
    RETRY_ATTEMPTS,
    RETRY_DELAY
)
from src.logger import log_success, log_error, log_info
import time

class StravonClient:
    def __init__(self):
        self.api_key = STRAVON_API_KEY
        self.base_url = STRAVON_API_URL
        self.endpoint_alteracoes = STRAVON_ENDPOINT_ALTERACOES
        self.timeout = REQUEST_TIMEOUT
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def create_alteracao(self, data):
        """Cria uma alteração de pedido no Stravon e deixa aberta para autorização"""
        url = f"{self.base_url}{self.endpoint_alteracoes}"

        payload = {
            "tipo": "alteracao_item",
            "pedido_id": data["pedido_id"],
            "item": data["item"],
            "quantidade": data["quantidade"],
            "preco": data["preco"] if data["preco"] > 0 else None,
            "cliente": data["cliente"],
            "motivo": data["motivo"],
            "origem": "maily_automatico",
            "status": "pendente",  # Deixa aberto para autorização
            "ticket_id": data["ticket_id"],
            "mensagem_cliente": data["mensagem_original"]
        }

        for attempt in range(RETRY_ATTEMPTS):
            try:
                log_info(f"Criando alteração no Stravon para pedido {data['pedido_id']} (tentativa {attempt + 1}/{RETRY_ATTEMPTS})")

                response = requests.post(
                    url,
                    headers=self.headers,
                    json=payload,
                    timeout=self.timeout
                )

                if response.status_code in [200, 201]:
                    response_data = response.json()
                    alteracao_id = response_data.get("id", "N/A")
                    log_success(f"Alteração criada com sucesso no Stravon", alteracao_id=alteracao_id, pedido=data["pedido_id"])
                    return True, alteracao_id

                elif response.status_code == 401:
                    log_error("Falha de autenticação com Stravon - Verificar STRAVON_API_KEY")
                    return False, None

                elif response.status_code == 404:
                    log_error(f"Pedido {data['pedido_id']} não encontrado no Stravon")
                    return False, None

                elif response.status_code == 409:
                    log_error(f"Alteração duplicada para pedido {data['pedido_id']}")
                    return False, None

                elif response.status_code == 400:
                    log_error(f"Dados inválidos para Stravon", response=response.text)
                    return False, None

                else:
                    log_error(f"Erro na API Stravon - Status {response.status_code}", response=response.text)
                    if attempt < RETRY_ATTEMPTS - 1:
                        time.sleep(RETRY_DELAY)
                    continue

            except requests.Timeout:
                log_error(f"Timeout ao conectar no Stravon (tentativa {attempt + 1})")
                if attempt < RETRY_ATTEMPTS - 1:
                    time.sleep(RETRY_DELAY)
                continue

            except requests.ConnectionError as e:
                log_error(f"Erro de conexão com Stravon - {str(e)}")
                if attempt < RETRY_ATTEMPTS - 1:
                    time.sleep(RETRY_DELAY)
                continue

            except Exception as e:
                log_error(f"Erro inesperado ao criar alteração - {str(e)}")
                return False, None

        log_error(f"Não conseguiu enviar alteração para Stravon após {RETRY_ATTEMPTS} tentativas")
        return False, None

    def verify_order_exists(self, pedido_id):
        """Verifica se pedido existe no Stravon antes de enviar alteração"""
        url = f"{self.base_url}/api/v1/pedidos/{pedido_id}"

        try:
            response = requests.get(
                url,
                headers=self.headers,
                timeout=self.timeout
            )

            if response.status_code == 200:
                log_success(f"Pedido {pedido_id} encontrado no Stravon")
                return True
            else:
                log_error(f"Pedido {pedido_id} não encontrado (status {response.status_code})")
                return False

        except Exception as e:
            log_error(f"Erro ao verificar pedido {pedido_id} - {str(e)}")
            return False

    def test_connection(self):
        """Testa conexão com Stravon API"""
        try:
            response = requests.get(
                f"{self.base_url}/health",
                headers=self.headers,
                timeout=self.timeout
            )

            if response.status_code == 200:
                log_success("Conexão com Stravon OK")
                return True
            else:
                log_error(f"Stravon respondeu com status {response.status_code}")
                return False

        except Exception as e:
            log_error(f"Não conseguiu conectar com Stravon - {str(e)}")
            return False
