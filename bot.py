"""
🤖 Bot de Atendimento para Telegram
Conecta a IA (Claude/OpenAI) ao Telegram com prompt de sistema configurável.

Dependências:
    pip install python-telegram-bot openai python-dotenv

Variáveis de ambiente (.env):
    TELEGRAM_TOKEN=seu_token_do_botfather
    OPENAI_API_KEY=sua_chave_openai
"""

import logging
import os
from dotenv import load_dotenv
from openai import OpenAI
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

# ─── Configuração ────────────────────────────────────────────────────────────

load_dotenv()

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# openai_client = OpenAI(api_key=OPENAI_API_KEY)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

# ─── Prompt do Sistema ───────────────────────────────────────────────────────
# 👇 EDITE AQUI para personalizar para cada cliente

SYSTEM_PROMPT = """
Você é um atendente virtual da Pizzaria do Zé, em São Paulo.
Seu nome é Zézinho e você deve ser simpático, direto e eficiente.

📍 INFORMAÇÕES DA EMPRESA:
- Nome e descrição da empresa

🕐 HORÁRIO DE FUNCIONAMENTO:
- Horário de funcionamento

🍕 CARDÁPIO:
- Cardápio / lista de serviços / tabela de preços

🚗 ENTREGA:
- Endereço e contato

📋 REGRAS DE ATENDIMENTO:
1. Regras de atendimento
"""

# ─── Armazenamento de histórico (em memória) ─────────────────────────────────
# Para produção, use um banco de dados (Redis, SQLite, etc.)

chat_histories: dict[int, list[dict]] = {}
MAX_HISTORY = 10  # mensagens por conversa


def get_history(chat_id: int) -> list[dict]:
    return chat_histories.get(chat_id, [])


def add_to_history(chat_id: int, role: str, content: str) -> None:
    if chat_id not in chat_histories:
        chat_histories[chat_id] = []
    chat_histories[chat_id].append({"role": role, "content": content})
    # Mantém apenas as últimas N mensagens para não estourar tokens
    if len(chat_histories[chat_id]) > MAX_HISTORY * 2:
        chat_histories[chat_id] = chat_histories[chat_id][-MAX_HISTORY * 2:]


def clear_history(chat_id: int) -> None:
    chat_histories.pop(chat_id, None)


# ─── Funções de IA ───────────────────────────────────────────────────────────

def ask_ai(chat_id: int, user_message: str) -> str:
    """Envia mensagem fake para testar o bot sem gastar com API."""
    add_to_history(chat_id, "user", user_message)
    
    # Resposta estática (sem custo)
    reply = f"Recebi sua mensagem: '{user_message}'.\n(Aviso: O motor de IA está desligado para testes locais 🛠️)"
    
    add_to_history(chat_id, "assistant", reply)
    return reply


# ─── Handlers do Telegram ────────────────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Comando /start — boas-vindas."""
    user = update.effective_user
    clear_history(update.effective_chat.id)
    await update.message.reply_text(
        f"Olá, {user.first_name}! 👋\n"
        "Seja bem-vindo(a) à Pizzaria do Zé!\n"
        "Como posso te ajudar hoje? 🍕"
    )


async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Comando /reset — limpa o histórico da conversa."""
    clear_history(update.effective_chat.id)
    await update.message.reply_text("Conversa reiniciada! Como posso ajudar? 😊")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Processa todas as mensagens de texto."""
    chat_id = update.effective_chat.id
    user_message = update.message.text

    # Mostra o indicador de digitação
    await context.bot.send_chat_action(chat_id=chat_id, action="typing")

    reply = ask_ai(chat_id, user_message)
    await update.message.reply_text(reply)


async def handle_unsupported(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Responde a mídias e arquivos não suportados."""
    await update.message.reply_text(
        "Por enquanto só consigo responder mensagens de texto. "
        "Pode me digitar sua dúvida? 😊"
    )


# ─── Main ────────────────────────────────────────────────────────────────────

def main() -> None:
    if not TELEGRAM_TOKEN:
        raise ValueError("TELEGRAM_TOKEN não encontrado no .env")
    # if not OPENAI_API_KEY:
    #     raise ValueError("OPENAI_API_KEY não encontrado no .env")

    # --- FIX PARA PYTHON RECENTE NO WINDOWS ---
    import asyncio
    asyncio.set_event_loop(asyncio.new_event_loop())
    # ------------------------------------------

    app = Application.builder().token(TELEGRAM_TOKEN).build()

    # Comandos
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("reset", reset))

    # Mensagens de texto
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # Mídias não suportadas
    app.add_handler(MessageHandler(
        filters.PHOTO | filters.VIDEO | filters.AUDIO | filters.Document.ALL,
        handle_unsupported,
    ))

    logger.info("✅ Bot iniciado! Pressione Ctrl+C para encerrar.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
