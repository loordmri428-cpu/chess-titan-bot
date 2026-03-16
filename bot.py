from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

from analysis import analyze_pgn
from puzzle import random_puzzle
from coach import coach_comment

TOKEN = "8662624271:AAFmWwhY_aPcT64F4LdyYSfrFO_sDIZVIGI"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = (
        "♟ Chess Titan AI\n\n"
        "البوت جاهز لتحليل مباريات الشطرنج.\n\n"
        "Commands:\n"
        "/analyze تحليل مباراة\n"
        "/puzzle لغز شطرنج\n"
    )

    await update.message.reply_text(text)


async def analyze(update: Update, context: ContextTypes.DEFAULT_TYPE):

    context.user_data["awaiting_pgn"] = True

    await update.message.reply_text(
        "أرسل PGN المباراة الآن."
    )


async def receive_pgn(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not context.user_data.get("awaiting_pgn"):
        return

    pgn = update.message.text

    try:

        result = analyze_pgn(pgn)

        await update.message.reply_text(result[:3500])

    except Exception as e:

        await update.message.reply_text("حدث خطأ في التحليل.")

    context.user_data["awaiting_pgn"] = False


async def puzzle(update: Update, context: ContextTypes.DEFAULT_TYPE):

    fen, title = random_puzzle()

    await update.message.reply_text(
        f"🎯 Puzzle\n{title}\n\nFEN:\n{fen}"
    )


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("analyze", analyze))
app.add_handler(CommandHandler("puzzle", puzzle))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receive_pgn))

print("Chess Titan running...")

app.run_polling()