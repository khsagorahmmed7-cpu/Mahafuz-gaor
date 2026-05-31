import sqlite3

from telegram import (
    Update,
    ReplyKeyboardMarkup
)

from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = "8619740786:AAHvm4APf4jLYYgRc0WWr8lUvU3iTvRlS74"

# Database
db = sqlite3.connect("bot.db", check_same_thread=False)
cursor = db.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    user_id INTEGER PRIMARY KEY,
    username TEXT,
    balance REAL DEFAULT 0
)
""")

db.commit()

# Menu
menu = ReplyKeyboardMarkup(
    [
        ["📋 কাজ", "💰 ব্যালেন্স"],
        ["👥 রেফার", "🆔 আইডি"],
        ["🆘 Support"]
    ],
    resize_keyboard=True
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user = update.effective_user

    cursor.execute(
        "INSERT OR IGNORE INTO users(user_id,username) VALUES(?,?)",
        (user.id, user.username)
    )

    db.commit()

    await update.message.reply_text(
        "🌾 Easy Farmer Bot এ স্বাগতম",
        reply_markup=menu
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text
    user_id = update.effective_user.id

    if text == "💰 ব্যালেন্স":

        cursor.execute(
            "SELECT balance FROM users WHERE user_id=?",
            (user_id,)
        )

        balance = cursor.fetchone()[0]

        await update.message.reply_text(
            f"💰 আপনার ব্যালেন্স: {balance} টাকা"
        )

    elif text == "👥 রেফার":

        bot_username = "@Easyfarmerprojejt_botbot"

        link = f"https://t.me/{bot_username}?start={user_id}"

        await update.message.reply_text(
            f"👥 আপনার রেফার লিংক:\n\n{link}"
        )

    elif text == "🆔 আইডি":

        await update.message.reply_text(
            f"🆔 আপনার আইডি: {user_id}"
        )

    elif text == "🆘 Support":

        await update.message.reply_text(
            "📞 Support: @Khondokar_mahafuz"
        )

    elif text == "📋 কাজ":

        await update.message.reply_text(
            "📋 কাজ:\n\nTelegram Channel Join করুন\nReward: 5 টাকা"
        )


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, buttons)
)

print("Bot Running...")

app.run_polling()