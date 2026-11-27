# 📤 Configurar no GitHub

Instruções para colocar o projeto no GitHub.

---

## ✅ Pré-requisitos

1. **Git instalado**
   - Download: https://git-scm.com/download/win
   - Verificar: `git --version` no PowerShell

2. **Conta GitHub**
   - Criar em: https://github.com/signup

3. **Credenciais configuradas**
   ```bash
   git config --global user.name "Seu Nome"
   git config --global user.email "seu@email.com"
   ```

---

## 🚀 Passos para Fazer Push

### 1. Criar repositório no GitHub

1. Acesse: https://github.com/new
2. **Repository name:** `maily-stravon-automacao`
3. **Description:** Automação de alterações de pedidos (Maily → Stravon)
4. **Visibilidade:** Private (ou Public, sua escolha)
5. ✅ **NÃO inicializar** com README (já temos)
6. Clique em "Create repository"

---

### 2. Fazer push do código

No PowerShell, dentro da pasta do projeto:

```powershell
# Inicializar Git
git init

# Adicionar repositório remoto
git remote add origin https://github.com/SEU_USUARIO/maily-stravon-automacao.git

# Verificar
git remote -v

# Adicionar todos os arquivos
git add .

# Fazer commit inicial
git commit -m "Initial commit: Maily→Stravon automation project"

# Fazer push (pode pedir credenciais)
git branch -M main
git push -u origin main
```

---

### 3. Configurar credenciais (primeira vez)

Quando pedir credenciais:

**Opção 1: Personal Access Token (Recomendado)**

1. GitHub → Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. Scopes: `repo`, `workflow`
4. Copy token
5. Cole no PowerShell quando pedir

**Opção 2: SSH (Avançado)**

Veja: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

---

## 📋 Estrutura Final no GitHub

```
maily-stravon-automacao/
├── README.md
├── .gitignore
├── .env.example
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── GITHUB_SETUP.md (este arquivo)
├── docs/
│   ├── BRIEFING_DESENVOLVIMENTO.md
│   ├── Documento_Tecnico_Automacao.md
│   └── DEMO_INTERATIVA.md
└── src/
    ├── __init__.py
    ├── main.py
    ├── maily_client.py
    ├── stravon_client.py
    ├── data_extractor.py
    ├── validators.py
    └── logger.py
```

---

## 🔒 Proteger Informações Sensíveis

**NUNCA commitar:**
- `.env` (use `.env.example`)
- Credenciais
- Tokens de API
- Dados sensíveis

Já incluímos um `.gitignore` que protege essas coisas.

---

## 👥 Compartilhar com Desenvolvedor

Após fazer push:

1. GitHub → Settings → Collaborators
2. Convide o desenvolvedor
3. Dê permissão `Write` ou `Admin`
4. Ele pode clonar e trabalhar

**Link para o desenvolvedor:**
```
https://github.com/SEU_USUARIO/maily-stravon-automacao
```

---

## 🔄 Atualizar o Repositório

Quando fazer mudanças localmente:

```powershell
git status                    # Ver mudanças
git add .                     # Adicionar tudo
git commit -m "Descrição"     # Fazer commit
git push origin main          # Fazer push
```

---

## 🆘 Problemas Comuns

### "fatal: not a git repository"
```powershell
git init
git remote add origin https://github.com/...
```

### "Permission denied (publickey)"
Use Token em vez de SSH, ou configure SSH:
https://docs.github.com/en/authentication/connecting-to-github-with-ssh

### "Updates were rejected because the tip of your current branch is behind"
```powershell
git pull origin main
git push origin main
```

---

## ✅ Pronto!

Seu projeto está no GitHub e pronto para o desenvolvedor clonar e trabalhar!

**Próximas ações:**
1. ✅ Convide o desenvolvedor
2. ✅ Envie o link: `https://github.com/SEU_USUARIO/maily-stravon-automacao`
3. ✅ Ele clona: `git clone https://github.com/SEU_USUARIO/maily-stravon-automacao.git`
4. ✅ Pronto para implementar!

---

**Precisa de ajuda?** Consulte a documentação do GitHub:
https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories
