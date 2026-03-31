from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "SEU_TOKEN_AQUI"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 Bem-vindo à LW TECH\n\n"
        "📦 /servicos\n🛒 /comprar\n💬 /suporte"
    )

async def servicos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💻 Sites – R$15\n"
        "🤖 Bots – R$15\n"
        "🎮 Scripts Roblox – R$10"
    )

async def comprar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🛒 Envie o serviço + detalhes\n💳 Pagamento via Pix"
    )

async def suporte(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💬 Fale comigo: @SEU_USER"
    )

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("servicos", servicos))
app.add_handler(CommandHandler("comprar", comprar))
app.add_handler(CommandHandler("suporte", suporte))

app.run_polling()