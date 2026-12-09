# 🚀 Automação Maily → Stravon

Automação diária que busca tickets "alteração de pedido" no Maily e cria alterações no Stravon para autorização.

**Fluxo:** Todo dia às 08:00 → Busca tickets Maily → Extrai dados → Valida → Cria no Stravon (pendente)

---

## 📋 Instruções Rápidas

### 1️⃣ Instalar dependências
```bash
pip install -r requirements.txt
```

### 2️⃣ Configurar credenciais (.env)
```bash
# Edite o arquivo .env:
MAILY_API_KEY=sua_chave_maily
STRAVON_API_KEY=sua_chave_stravon
SCHEDULE_HOUR=8        # Hora de execução (08:00)
TIMEZONE=America/Sao_Paulo
```

### 3️⃣ Testar o parser
```bash
python tests/test_extractor.py
```

### 4️⃣ Executar a automação
```bash
python src/main.py
```

---

## 🔄 Como Funciona

```
08:00 (todo dia)
    ↓
Busca tickets "abertos" com "alteração" no Maily
    ↓
Para cada ticket:
  1. Extrai dados (pedido_id, item, quantidade, preço, cliente)
  2. Valida se todos os campos obrigatórios estão presentes
  3. Verifica se pedido existe no Stravon
  4. Cria alteração no Stravon com status "pendente"
  5. Marca ticket como processado no Maily
    ↓
Logs detalhados de cada ação
    ↓
Aguarda próxima execução (08:00 do dia seguinte)
```

---

## 📂 Estrutura

```
maily-stravon/
├── src/
│   ├── main.py              # Scheduler + orquestrador
│   ├── maily_client.py      # API do Maily
│   ├── stravon_client.py    # API do Stravon
│   ├── data_extractor.py    # Parser de tickets
│   ├── validators.py        # Validação de dados
│   └── logger.py            # Logging
├── config/
│   └── settings.py          # Configurações
├── tests/
│   └── test_extractor.py    # Teste do parser
├── logs/
│   └── app.log              # Log de execuções
├── .env                     # Credenciais (NÃO committar)
├── requirements.txt         # Dependências Python
└── README.md
```

---

## 📝 Formato do Ticket (Maily)

A automação busca tickets **abertos** com a palavra **"alteração"** no título ou corpo.

**Exemplo esperado:**
```
Subject: Alteração de Pedido #PED-999
Body:
Cliente: João Silva
Item: SKU-001
Quantidade: 5
Preço: R$ 100,00
Motivo: Cliente pediu para aumentar quantidade
```

A automação extrai:
- ✅ pedido_id: PED-999
- ✅ cliente: João Silva  
- ✅ item: SKU-001
- ✅ quantidade: 5
- ✅ preco: 100.00

---

## 📊 Logs

Cada execução gera logs detalhados em `logs/app.log`:

```
[2026-12-09 08:00:00] INFO - ============================================================
[2026-12-09 08:00:00] INFO - ⏰ EXECUTANDO AUTOMAÇÃO
[2026-12-09 08:00:00] INFO - Encontrados 2 tickets com alteração
[2026-12-09 08:00:05] INFO - ✅ Ticket TKT-001 processado com sucesso!
[2026-12-09 08:00:10] INFO - ❌ Ticket TKT-002 falhou na validação
[2026-12-09 08:00:10] INFO - 📊 RESUMO: 1 sucesso, 1 erro
```

---

## 🛠️ Tecnologias

- **Python 3.9+**
- **APScheduler** - Scheduler de tarefas
- **Requests** - HTTP client
- **python-dotenv** - Variáveis de ambiente

---

## ✅ Checklist

- [x] Código implementado e testado
- [x] Scheduler configurável (hora/timezone)
- [x] Parser de dados robusto (regex)
- [x] Validação de dados obrigatórios
- [x] Logging detalhado
- [x] Tratamento de erros e retries
- [x] Pronto para produção

**Próximo:** Adicionar credenciais reais no `.env` e rodar!

---

**Última atualização:** 09 de Dezembro de 2026
