from src.logger import log_success, log_error, log_warning

class DataValidator:
    """Validação de dados extraídos dos tickets"""

    def __init__(self):
        self.errors = []

    def validate(self, data):
        """Valida todos os campos obrigatórios"""
        self.errors = []

        if not data:
            log_error("Dados vazios para validar")
            return False

        # Validações obrigatórias
        checks = [
            ("pedido_id", self._validate_pedido_id),
            ("item", self._validate_item),
            ("quantidade", self._validate_quantidade),
            ("cliente", self._validate_cliente),
        ]

        all_valid = True
        for field, validator in checks:
            if not validator(data.get(field)):
                all_valid = False

        if all_valid:
            log_success("Validação OK - Todos os campos obrigatórios presentes")
        else:
            log_error(f"Validação falhou - Erros: {', '.join(self.errors)}")

        return all_valid

    def _validate_pedido_id(self, value):
        """Valida ID do pedido"""
        if not value:
            self.errors.append("pedido_id ausente")
            return False

        if len(str(value)) < 3:
            self.errors.append("pedido_id muito curto")
            return False

        return True

    def _validate_item(self, value):
        """Valida código do item"""
        if not value:
            self.errors.append("item ausente")
            return False

        if len(str(value)) < 2:
            self.errors.append("item inválido")
            return False

        return True

    def _validate_quantidade(self, value):
        """Valida quantidade"""
        if value is None:
            self.errors.append("quantidade ausente")
            return False

        try:
            qty = int(value)
            if qty <= 0:
                self.errors.append("quantidade deve ser > 0")
                return False
            return True
        except (ValueError, TypeError):
            self.errors.append("quantidade deve ser um número")
            return False

    def _validate_cliente(self, value):
        """Valida nome do cliente"""
        if not value:
            log_warning("cliente ausente - será preenchido com 'N/A'")
            return True  # Não é bloqueante

        if len(str(value)) < 2:
            log_warning("cliente muito curto")

        return True

    def _validate_price(self, value):
        """Valida preço (opcional)"""
        if value is None:
            return True  # Preço é opcional

        try:
            price = float(value)
            if price <= 0:
                self.errors.append("preço deve ser > 0")
                return False
            return True
        except (ValueError, TypeError):
            self.errors.append("preço deve ser um número")
            return False

    def sanitize(self, data):
        """Limpa e padroniza os dados"""
        if not data:
            return None

        return {
            "ticket_id": str(data.get("ticket_id", "")).strip(),
            "pedido_id": str(data.get("pedido_id", "")).strip().upper(),
            "item": str(data.get("item", "")).strip().upper(),
            "quantidade": int(data.get("quantidade", 0)),
            "preco": float(data.get("preco", 0)) if data.get("preco") else 0,
            "cliente": str(data.get("cliente", "N/A")).strip(),
            "motivo": str(data.get("motivo", "Alteração solicitada via Maily")).strip(),
            "timestamp": data.get("timestamp"),
            "mensagem_original": str(data.get("mensagem_original", "")).strip()
        }
