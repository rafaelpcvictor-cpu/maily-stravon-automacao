# ▶️ COMO COMEÇAR

## 1️⃣ Configure as Credenciais

Abra o arquivo `.env` e preencha com suas chaves de API:

```env
# Maily API - obtenha em https://dashboard.maily.com/settings/api
MAILY_API_KEY=sua_chave_aqui_123abc
MAILY_API_URL=https://api.maily.com

# Stravon API - obtenha em https://dashboard.stravon.com/settings/api
STRAVON_API_KEY=sua_chave_aqui_xyz789
STRAVON_API_URL=https://api.stravon.com

# Horário de execução
SCHEDULE_HOUR=8        # 08:00 (você pode mudar)
SCHEDULE_MINUTE=0
TIMEZONE=America/Sao_Paulo
```

## 2️⃣ Teste o Parser (Opcional)

Verificar se está extraindo dados corretamente:

```bash
python tests/test_extractor.py
```

Esperado:
```
Teste 1: Extração de dados estruturados
  ✅ Pedido ID: ped-999
  ✅ Cliente: joão silva
  ✅ Item: sku-001
  ✅ Quantidade: 5
  ✅ Preço: 100.0
  ✅ Dados validados com sucesso
```

## 3️⃣ Execute a Automação

**Windows (PowerShell):**
```powershell
.\run.ps1
```

**Windows (Cmd) ou Linux/Mac:**
```bash
python src/main.py
```

Esperado:
```
============================================================
🚀 Iniciando Automação Maily → Stravon
============================================================
[INFO] Testando conexões com as APIs...
[OK] Ambas as APIs conectadas e funcionando
[INFO] Tarefa agendada para: 08:00 (America/Sao_Paulo)
[OK] Scheduler iniciado - Próxima execução: 08:00
```

## 4️⃣ Acompanhe os Logs

Enquanto a automação roda, os logs aparecem em:
- **Console**: Em tempo real
- **Arquivo**: `logs/app.log`

```bash
# Windows - acompanhar logs em tempo real
Get-Content logs/app.log -Wait

# Linux/Mac
tail -f logs/app.log
```

---

## ✅ Próximos Passos

1. **Testar com dados reais**: Crie um ticket de teste no Maily com "alteração" no título
2. **Verificar no Stravon**: Confirmar que a alteração foi criada como "pendente"
3. **Produção**: Deixar rodando 24/7 (Docker recomendado)

---

## 🛠️ Troubleshooting

### "MAILY_API_KEY não está configurada"
- ✅ Preencha o `.env` com suas credenciais

### "Conexão recusada / Timeout"
- ✅ Verifique se as URLs estão corretas
- ✅ Verifique sua conexão de internet
- ✅ Verifique se as APIs estão online

### "Nenhum ticket encontrado"
- ✅ Crie um ticket de teste no Maily com "alteração" no título
- ✅ Certifique-se de que o ticket está com status "aberto"

### "Dados não extraem corretamente"
- ✅ Ajuste os padrões REGEX em `src/data_extractor.py`
- ✅ Adapte para o formato do seu ticket

---

## 📝 Formato Esperado do Ticket

A automação busca por tickets **abertos** com a palavra **"alteração"**:

```
Subject: Alteração de Pedido #PED-999
Body:
Cliente: João Silva
Item: SKU-001
Quantidade: 5
Preço: R$ 100,00
Motivo: Cliente pediu para aumentar quantidade
```

---

## 🚀 Pronto!

Sua automação está configurada. Aguarde até **08:00** (ou a hora que configurou) para a primeira execução automática!

Para executar agora (teste):
1. Abra `src/main.py` 
2. Descomente a última linha: `_execute_automation()`
3. Execute: `python src/main.py`

---

**Precisa de ajuda?** Verifique os logs em `logs/app.log`
