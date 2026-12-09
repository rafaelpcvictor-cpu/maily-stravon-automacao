import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.data_extractor import DataExtractor
from src.validators import DataValidator

def test_data_extractor():
    """Testa extração de dados de tickets de exemplo"""

    extractor = DataExtractor()
    validator = DataValidator()

    # Exemplo 1: Formato estruturado
    ticket1 = {
        "id": "TKT-001",
        "subject": "Alteração de Pedido #PED-999",
        "body": """
            Cliente: João Silva
            Item: SKU-001
            Quantidade: 5
            Preço: R$ 100,00
            Motivo: Cliente pediu para aumentar quantidade
        """,
        "created_at": "2026-12-09T08:00:00Z"
    }

    print("Teste 1: Extração de dados estruturados")
    data = extractor.extract(ticket1)

    if data:
        print(f"  ✅ Pedido ID: {data['pedido_id']}")
        print(f"  ✅ Cliente: {data['cliente']}")
        print(f"  ✅ Item: {data['item']}")
        print(f"  ✅ Quantidade: {data['quantidade']}")
        print(f"  ✅ Preço: {data['preco']}")

        # Validação
        if validator.validate(data):
            print("  ✅ Dados validados com sucesso")
            clean = validator.sanitize(data)
            print(f"  ✅ Dados sanitizados: {clean}")
        else:
            print("  ❌ Falha na validação")
    else:
        print("  ❌ Falha na extração")

    # Exemplo 2: Formato livre
    ticket2 = {
        "id": "TKT-002",
        "subject": "Alteração solicitada",
        "body": """
            Olá, preciso alterar o pedido PED-500.
            Novo item: SKU-XYZ-123
            Nova quantidade: 10 unidades
            Preço sugerido: 50.00
        """,
        "created_at": "2026-12-09T08:30:00Z"
    }

    print("\nTeste 2: Extração de dados em formato livre")
    data = extractor.extract(ticket2)

    if data:
        print(f"  ✅ Pedido ID: {data['pedido_id']}")
        print(f"  ✅ Item: {data['item']}")
        print(f"  ✅ Quantidade: {data['quantidade']}")
        print(f"  ✅ Preço: {data['preco']}")
    else:
        print("  ❌ Falha na extração")

if __name__ == "__main__":
    test_data_extractor()
