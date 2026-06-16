# 🤖 Bot de Atendimento para Telegram

Atendente virtual inteligente para Telegram, conectado à API da OpenAI (GPT-4o-mini).

> **Transforme o atendimento da sua empresa em automático e inteligente em menos de 1 hora.**
> Este projeto é um motor de IA pronto para ser personalizado para qualquer nicho (restaurantes, clínicas, lojas). Ele atua como um funcionário que conhece seu cardápio/serviços, regras e horários, atendendo e filtrando seus clientes 24h por dia, sem intervenção manual.

### ✨ Funcionalidades
* **Memória de Contexto:** O bot lembra das últimas mensagens para manter uma conversa natural.
* **Proteção de Custos:** Limite automático de histórico para não estourar a cota da OpenAI.
* **UX Amigável:** Indicador de "digitando..." enquanto a IA processa a resposta.
* **Fácil Customização:** Prompt isolado do código principal para rápida adaptação a novos clientes.

## ⚡ Instalação em 4 passos

### 1. Instale as dependências
```bash
pip install -r requirements.txt
```

### 2. Configure as chaves
```bash
cp .env.example .env
# Edite o .env com seu editor favorito e preencha:
# - TELEGRAM_TOKEN  → obtido no @BotFather
# - OPENAI_API_KEY  → obtido em platform.openai.com
```

### 3. Personalize o bot para o cliente
Abra `bot.py` e edite a variável `SYSTEM_PROMPT` com:
- Nome e descrição da empresa
- Horário de funcionamento
- Cardápio / lista de serviços / tabela de preços
- Regras de atendimento
- Endereço e contato

### 4. Rode o bot
```bash
python bot.py
```

---

## 🎛️ Como obter o token do Telegram

1. Abra o Telegram e procure por **@BotFather**
2. Envie `/newbot`
3. Escolha um nome e um username para o bot
4. Copie o token gerado para o `.env`

---

## 💡 Personalizações comuns

### Trocar o modelo de IA
No `bot.py`, linha `model="gpt-4o-mini"`:
- `gpt-4o-mini` → mais barato, ideal para atendimento simples (~R$ 0,001 por mensagem)
- `gpt-4o` → mais inteligente, para casos complexos (~R$ 0,05 por mensagem)

### Salvar histórico permanentemente
Substitua o dicionário `chat_histories` por um banco SQLite ou Redis para não perder histórico ao reiniciar.

### Rodar em produção (VPS)
```bash
# Com systemd ou PM2 para manter o bot sempre ativo
nohup python bot.py &
```

---

## 📊 Custo estimado (OpenAI)

| Mensagens/dia | Custo estimado/mês |
|---|---|
| 50 mensagens | ~R$ 2,00 |
| 200 mensagens | ~R$ 8,00 |
| 1000 mensagens | ~R$ 40,00 |

Valores aproximados com gpt-4o-mini em Jun/2026
