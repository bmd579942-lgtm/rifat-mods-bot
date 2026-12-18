import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = 8871681180
CHANNEL_USERNAME = "@bijoytechz"

logging.basicConfig(level=logging.INFO)

apk_db = {
    "capcut": {"name": "CapCut Pro", "price": "150৳", "desc": "CapCut Pro Premium - 1 Month"},
    "picsart": {"name": "PicsArt Gold", "price": "120৳", "desc": "PicsArt Gold Premium - 1 Month"},
    "canva": {"name": "Canva Pro", "price": "100৳", "desc": "Canva Pro - 1 Month"},
}

async def check_joined(user_id, context):
    try:
        member = await context.bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not await check_joined(user_id, context):
        keyboard = [[InlineKeyboardButton("📢 Join Channel", url=f"https://t.me/{CHANNEL_USERNAME[1:]}")],
                    [InlineKeyboardButton("✅ I Joined", callback_data="check_join")]]
        await update.message.reply_text("👋 Bot use korte hole age Channel e Join koro!", reply_markup=InlineKeyboardMarkup(keyboard))
        return
    keyboard = [[InlineKeyboardButton("🛒 Shop", callback_data="shop")],
                [InlineKeyboardButton("💬 Support", callback_data="support")]]
    await update.message.reply_text("👋 Welcome to Rifat Mods Bot!", reply_markup=InlineKeyboardMarkup(keyboard))

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "check_join":
        if await check_joined(query.from_user.id, context):
            await query.edit_message_text("✅ Joined! /start dao abar.")
        else:
            await query.answer("Age Join koro!", show_alert=True)
    elif query.data == "shop":
        text = "🛒 Shop:\n\n"
        for k, v in apk_db.items():
            text += f"{v['name']} - {v['price']}\n{v['desc']}\n\n"
        await query.edit_message_text(text)
    elif query.data == "support":
        await query.edit_message_text("💬 Admin: @RifatMods")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
