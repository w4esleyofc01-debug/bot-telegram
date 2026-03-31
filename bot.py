from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8621589584:AAGy0hk35HERULlCetaklOLjpNzCsvcPqBA"

# MENU PRINCIPAL
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📦 Serviços", callback_data="servicos")],
        [InlineKeyboardButton("🛒 Comprar", callback_data="comprar")],
        [InlineKeyboardButton("💬 Suporte", callback_data="suporte")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "🚀 Bem-vindo à LW TECH\n\nEscolha uma opção:",
        reply_markup=reply_markup
    )

# CLIQUES DOS BOTÕES
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "servicos":
        await query.edit_message_text(
            "📦 NOSSOS SERVIÇOS:\n\n"
            "💻 Sites – R$15\n"
            "🤖 Bots – R$15\n"
            "🎮 Scripts – R$10"
        )

    elif query.data == "comprar":
        await query.edit_message_text(
            "🛒 COMO COMPRAR:\n\n"
            "Envie o serviço + detalhes\n"
            "💳 Pagamento via Pix\n"
            "⚡ Entrega rápida!"
        )

    elif query.data == "suporte":
        await query.edit_message_text(
            "💬 Fale comigo:\n@lwofc01"
        )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

app.run_polling()
