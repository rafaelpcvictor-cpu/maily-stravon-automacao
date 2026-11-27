# 🚀 Automação Maily → Stravon

Automatiza a criação de alterações de pedidos do Maily para o Stravon.

**Redução de tempo:** 10-15 min → <1 min (93% de redução)

---

## 📋 Documentação

- **[BRIEFING_DESENVOLVIMENTO.md](docs/BRIEFING_DESENVOLVIMENTO.md)** ← COMECE AQUI
  - Objetivo, fluxo, dados a extrair
  - APIs (Maily e Stravon)
  - Código exemplo em Python
  - Checklist de entrega

- **[Documento_Tecnico_Automacao.md](docs/Documento_Tecnico_Automacao.md)**
  - Especificação completa
  - Padrões regex detalhados
  - Arquitetura e deployment
  - Testes e logging

- **[DEMO_INTERATIVA.md](docs/DEMO_INTERATIVA.md)**
  - Link para demonstração visual
  - Como testar funcionamento

---

## 🏗️ Estrutura do Projeto

```
maily-stravon-automacao/
├── docs/
│   ├── BRIEFING_DESENVOLVIMENTO.md
│   ├── Documento_Tecnico_Automacao.md
│   └── DEMO_INTERATIVA.md
├── src/
│   ├── __init__.py
│   ├── main.py                 # Orquestrador principal
│   ├── maily_client.py         # Integração Maily API
│   ├── stravon_client.py       # Integração Stravon API
│   ├── data_extractor.py       # Parser de emails
│   ├── validators.py           # Validação de dados
│   └── logger.py               # Logging
├── tests/
│   ├── __init__.py
│   ├── test_extractor.py
│   ├── test_validators.py
│   └── test_integration.py
├── config/
│   ├── __init__.py
│   └── settings.py             # Configurações
├── .env.example                # Template variáveis ambiente
├── .gitignore                  # Arquivo Git
├── requirements.txt            # Dependências Python
├── Dockerfile                  # Dockerfile para container
├── docker-compose.yml          # Docker Compose
└── README.md                   # Este arquivo
```

---

## 🚀 Quick Start

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/maily-stravon-automacao.git
cd maily-stravon-automacao
```

### 2. Configure o ambiente
```bash
# Copie o template de variáveis
cp .env.example .env

# Edite .env com suas credenciais
# MAILY_API_KEY=sua_chave_aqui
# STRAVON_API_KEY=sua_chave_aqui
```

### 3. Instale dependências
```bash
pip install -r requirements.txt
```

### 4. Execute o bot
```bash
python src/main.py
```

---

## 📚 Começar a Implementar

**Leia primeiro:** [BRIEFING_DESENVOLVIMENTO.md](docs/BRIEFING_DESENVOLVIMENTO.md)

Ele contém:
- O que fazer passo a passo
- APIs esperadas (Maily e Stravon)
- Código exemplo
- Checklist de entrega

---

## 🛠️ Stack Recomendado

- **Python:** 3.9+
- **Framework:** FastAPI + APScheduler
- **Deployment:** Docker ou servidor próprio
- **Banco:** PostgreSQL (opcional, para logs)

---

## ✅ Critérios de Sucesso

- [x] Automatizar 100% das alterações
- [x] Tempo < 3 segundos por alteração
- [x] Taxa sucesso > 99%
- [x] Rastreabilidade completa
- [x] Logging detalhado

---

## 📞 Dúvidas?

Consulte a documentação ou abra uma issue no repositório.

---

## 📋 Checklist de Implementação

- [ ] APIs confirmadas (endpoints, autenticação)
- [ ] Ambiente de desenvolvimento setup
- [ ] Extração de dados implementada
- [ ] Validação de dados implementada
- [ ] Integração com APIs completa
- [ ] Logging configurado
- [ ] Testes unitários passando
- [ ] Testes de integração OK
- [ ] Deploy em staging
- [ ] Deploy em produção
- [ ] Monitoramento ativo

---

**Última atualização:** 27 de Novembro de 2024
