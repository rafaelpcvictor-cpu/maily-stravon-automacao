import re
from src.logger import log_success, log_error, log_info

class DataExtractor:
    """
    Parser para extrair dados de alteração de pedidos a partir de mensagens de tickets

    Exemplo de mensagem esperada:
    "Alteração de Pedido #PED-999
    Cliente: João Silva
    Item: SKU-001
    Quantidade: 5
    Preço: R$ 100,00
    Motivo: Cliente pediu para aumentar quantidade"
    """

    def __init__(self):
        self.patterns = {
            'pedido_id': r'(?:pedido|order|n[úu]mero|#)\s*[\#]?(\w+-?\d+)',
            'cliente': r'(?:cliente|customer):\s*(.+?)(?:\n|$)',
            'item': r'(?:item|sku|produto|product):\s*(.+?)(?:\n|$)',
            'quantidade': r'(?:quantidade|qtd|quantity|qte):\s*(\d+)',
            'preco': r'(?:preço|pre[cç]o|price|valor):\s*(?:R\$\s*)?(\d+[.,]\d{2})',
            'motivo': r'(?:motivo|reason|justificativa):\s*(.+?)(?:\n|$)'
        }

    def extract(self, ticket):
        """Extrai dados de um ticket do Maily"""
        try:
            subject = ticket.get("subject", "")
            body = ticket.get("body", "")
            full_text = f"{subject}\n{body}".lower()

            log_info(f"Extraindo dados do ticket {ticket.get('id')}")

            data = {
                "ticket_id": ticket.get("id"),
                "timestamp": ticket.get("created_at"),
                "pedido_id": self._extract_field(full_text, "pedido_id"),
                "cliente": self._extract_field(full_text, "cliente"),
                "item": self._extract_field(full_text, "item"),
                "quantidade": self._extract_number(full_text, "quantidade"),
                "preco": self._extract_price(full_text),
                "motivo": self._extract_field(full_text, "motivo"),
                "mensagem_original": body
            }

            # Log dos dados extraídos
            log_success(
                f"Dados extraídos: Pedido={data['pedido_id']}, "
                f"Item={data['item']}, Qtd={data['quantidade']}"
            )

            return data

        except Exception as e:
            log_error(f"Erro ao extrair dados do ticket - {str(e)}")
            return None

    def _extract_field(self, text, field_type):
        """Extrai um campo usando regex"""
        pattern = self.patterns.get(field_type)
        if not pattern:
            return None

        match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
        if match:
            value = match.group(1).strip() if match.groups() else match.group(0).strip()
            return value if value else None

        return None

    def _extract_number(self, text, field_type):
        """Extrai um número de um campo"""
        pattern = self.patterns.get(field_type)
        if not pattern:
            return None

        match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
        if match:
            try:
                return int(match.group(1))
            except (ValueError, IndexError):
                return None

        return None

    def _extract_price(self, text):
        """Extrai preço e converte para float"""
        pattern = self.patterns.get("preco")
        match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)

        if match:
            try:
                price_str = match.group(1)
                # Converter "100,00" ou "100.00" para float
                price_str = price_str.replace(",", ".")
                return float(price_str)
            except (ValueError, AttributeError):
                return None

        return None

    def add_custom_pattern(self, field_name, regex_pattern):
        """Permite adicionar padrões customizados"""
        self.patterns[field_name] = regex_pattern
        log_info(f"Padrão customizado adicionado para {field_name}")
