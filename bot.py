from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8621589584:AAGy0hk35HERULlCetaklOLjpNzCsvcPqBA"

# MENU PRINCIPAL
def menu_principal():
    keyboard = [
        [InlineKeyboardButton("📦 Serviços", callback_data="servicos")],
        [InlineKeyboardButton("🛒 Comprar", callback_data="comprar")],
        [InlineKeyboardButton("💬 Suporte", callback_data="suporte")]
    ]
    return InlineKeyboardMarkup(keyboard)

# BOTÃO VOLTAR
def botao_voltar():
    keyboard = [
        [InlineKeyboardButton("🔙 Voltar", callback_data="voltar")]
    ]
    return InlineKeyboardMarkup(keyboard)

# START
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 *Bem-vindo à LW TECH*\n\n"
        "💻 Criamos sites\n"
        "🤖 Bots automáticos\n"
        "🎮 Scripts exclusivos\n\n"
        "👇 Escolha uma opção:",
        reply_markup=menu_principal(),
        parse_mode="Markdown"
    )

# BOTÕES
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "servicos":
        await query.edit_message_text(
            "📦 *NOSSOS SERVIÇOS*\n\n"
            "💻 Sites – R$15\n"
            "🤖 Bots – R$15\n"
            "🎮 Scripts – R$10\n\n"
            "🔥 Entrega rápida\n"
            "💰 Preço acessível",
            reply_markup=botao_voltar(),
            parse_mode="Markdown"
        )

    elif query.data == "comprar":
        await query.edit_message_text(
            "🛒 *COMO COMPRAR*\n\n"
            "1️⃣ Escolha o serviço\n"
            "2️⃣ Envie os detalhes\n"
            "3️⃣ Faça o pagamento via Pix\n\n"
            "⚡ Entrega rápida garantida!",
            reply_markup=botao_voltar(),
            parse_mode="Markdown"
        )

    elif query.data == "suporte":
        await query.edit_message_text(
            "💬 *SUPORTE*\n\n"
            "Fale comigo:\n@lwofc01",
            reply_markup=botao_voltar(),
            parse_mode="Markdown"
        )

    elif query.data == "voltar":
        await query.edit_message_text(
            "🚀 *Bem-vindo à LW TECH*\n\nEscolha uma opção:",
            reply_markup=menu_principal(),
            parse_mode="Markdown"
        )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))

app.run_polling()
