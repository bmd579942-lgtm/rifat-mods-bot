import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters

BOT_TOKEN = "9207258531:AAFPJyC5HRd2WRmJsmAHAABNkVpN2uLdUMI"
CHANNEL_USERNAME = "@BIJOYMODS"
CHANNEL_LINK = "https://t.me/BIJOYMODS"
ADMIN_ID = 8871681180

apk_db = {}
apk_names = {}

logging.basicConfig(level=logging.INFO)

async def check_joined(context, user_id):
    try:
        member = await context.bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in ["member", "administrator", "creator"]
    except:
        return False

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    args = context.args
    apk_id = args[0] if args else None

    if not apk_id:
        await update.message.reply_text(
            "🔥 Welcome to RIFAT MODS 🇧🇩\n\n"
            "APK পাইতে চ্যানেল থেকে লিংকে ক্লিক করো 👇\n"
            f"{CHANNEL_LINK}"
        )
        return

    if not await check_joined(context, user_id):
        keyboard = [
            [InlineKeyboardButton("📢 Channel Join করো", url=CHANNEL_LINK)],
            [InlineKeyboardButton("✅ Verify - Join করছি", callback_data=f"verify_{apk_id}")]
        ]
        await update.message.reply_text(
            "⚠️ আগে চ্যানেলে Join করতে হবে!\n\n"
            "১. নিচে Join এ চাপ দাও\n"
            "২. Join করে Verify এ চাপ দাও",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
        return

    await send_apk(update, context, apk_id, user_id)

async def send_apk(update: Update, context, apk_id, user_id):
    if apk_id not in apk_db:
        await context.bot.send_message(user_id, "❌ এই APK টা পাওয়া যায় নাই!")
        return
    await context.bot.send_message(user_id, f"🔥 {apk_names.get(apk_id, 'RIFAT MODS APK')} ডাউনলোড হচ্ছে...")
    await context.bot.send_document(user_id, apk_db[apk_id], caption=f"✅ RIFAT MODS 🇧🇩\n\n📦 {apk_names.get(apk_id)}\n📢 {CHANNEL_LINK}")

async def verify_btn(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    apk_id = query.data.split("_")[1]
    user_id = query.from_user.id

    if await check_joined(context, user_id):
        await query.message.edit_text("✅ Verify হয়ে গেছে! APK পাঠাচ্ছি...")
        await send_apk(update, context, apk_id, user_id)
    else:
        await query.answer("❌ এখনো Join করো নাই! আগে Join করো", show_alert=True)

async def upload(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return
    await update.message.reply_text("📦 নতুন APK ফাইলটা পাঠাও bro!")
    context.user_data["waiting_apk"] = True

async def handle_apk(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id !=
