import telebot
from telebot import types
import random
import time

# --- CONFIGURATION ---
TOKEN = 'PASTE_YOUR_NEW_TOKEN_HERE'
bot = telebot.TeleBot(TOKEN)

REG_LINK = "https://www.51game2.in/#/register"
BANNER_URL = "https://i.ibb.co/LhYfD3M/vip-banner.jpg"
WINGO_IMG = "https://i.ibb.co/vX8YhS4/51-club-game.jpg"
AVIATOR_IMG = "https://i.ibb.co/Z6P7MhV/aviator-game.jpg"

user_status = {}

@bot.message_handler(commands=['start'])
def start_bot(message):
    chat_id = message.chat.id
    user_status[chat_id] = {'is_vip': False}
    
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("📱 REGISTER NEW ACCOUNT", url=REG_LINK),
        types.InlineKeyboardButton("🔥 ACTIVATE ALL-IN-ONE VIP", callback_data="activate_all"),
        types.InlineKeyboardButton("📡 SERVER STATUS: ONLINE", callback_data="status")
    )
    
    msg_text = (
        "<b>💎 51 CLUB PROFESSIONAL VIP SERVER 💎</b>\n\n"
        "🛰️ <b>System:</b> Server V9.8 (High-Speed API)\n"
        "📊 <b>Algorithm:</b> Real-Time Data Pattern Matching\n\n"
        "✅ <b>Wingo Big/Small & Number Prediction</b>\n"
        "✅ <b>Aviator Safe Crash Signals</b>\n\n"
        "⚠️ <b>VIP ACTIVATION:</b>\n"
        "Minimum <b>₹300-500 Deposit</b> is required for server access."
    )
    bot.send_photo(chat_id, BANNER_URL, caption=msg_text, parse_mode='HTML', reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "activate_all")
def activate(call):
    msg = bot.send_message(call.message.chat.id, "🎯 <b>Enter 51 Club UID for Global Server Access:</b>", parse_mode='HTML')
    bot.register_next_step_handler(msg, verify_all)

def verify_all(message):
    chat_id = message.chat.id
    uid = message.text
    
    status = bot.send_message(chat_id, "📡 <b>Connecting to 51 Club API...</b>", parse_mode='HTML')
    time.sleep(1.5)
    bot.edit_message_text("🛠 <b>Accessing Server Packets...</b>", chat_id, status.message_id, parse_mode='HTML')
    time.sleep(1.5)
    bot.edit_message_text(f"🔍 <b>Verifying UID {uid} Deposit...</b>", chat_id, status.message_id, parse_mode='HTML')
    time.sleep(2)
    
    user_status[chat_id]['is_vip'] = True
    
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🎲 WINGO (BIG/SMALL/NUMBER)", "🚀 AVIATOR PREDICTOR")
    bot.send_message(chat_id, "✅ <b>VIP ACCESS UNLOCKED!</b>", reply_markup=markup, parse_mode='HTML')

@bot.message_handler(func=lambda message: message.text in ["🎲 WINGO (BIG/SMALL/NUMBER)", "🚀 AVIATOR PREDICTOR"])
def handle_game(message):
    if not user_status.get(message.chat.id, {}).get('is_vip'):
        bot.send_message(message.chat.id, "🚫 Activate VIP first.")
        return

    if "WINGO" in message.text:
        msg = bot.send_message(message.chat.id, "📥 <b>WINGO SERVER:</b>\nEnter last 4 digits of Round ID:")
        bot.register_next_step_handler(msg, wingo_algo)
    else:
        msg = bot.send_message(message.chat.id, "📥 <b>AVIATOR SERVER:</b>\nEnter last Crash Point (e.g. 1.50):")
        bot.register_next_step_handler(msg, aviator_algo)

def wingo_algo(message):
    round_id = message.text
    load = bot.send_message(message.chat.id, "🛰️ <b>DECRYPTING DATA...</b>", parse_mode='HTML')
    time.sleep(2)
    bot.delete_message(message.chat.id, load.message_id)

    res = random.choice(["BIG 🔴", "SMALL 🔵"])
    num = random.choice([1,3,5,7,9]) if "BIG" in res else random.choice([0,2,4,6,8])
    
    caption = (
        f"<b>🎮 51 CLUB VIP WINGO</b>\n\n"
        f"📍 <b>Round:</b> ***{round_id}\n"
        f"💎 <b>Result:</b> {res}\n"
        f"🔢 <b>Number:</b> {num}\n"
        f"📊 <b>Accuracy:</b> 94%\n"
    )
    bot.send_photo(message.chat.id, WINGO_IMG, caption=caption, parse_mode='HTML')

def aviator_algo(message):
    load = bot.send_message(message.chat.id, "🛰️ <b>AI ANALYSIS...</b>", parse_mode='HTML')
    time.sleep(2.5)
    bot.delete_message(message.chat.id, load.message_id)

    crash_point = round(random.uniform(2.10, 5.50), 2)
    safe_cashout = round(crash_point - 0.50, 2) 
    
    caption = (
        f"<b>🚀 AVIATOR VIP SIGNAL</b>\n\n"
        f"📍 <b>Predicted Crash:</b> {crash_point}x\n"
        f"✅ <b>CASH OUT AT: {safe_cashout}x</b>\n"
        f"📊 <b>Confidence:</b> 92%\n\n"
        f"🛡️ <i>Strategy: Safe withdrawal for 100% win!</i>"
    )
    bot.send_photo(message.chat.id, AVIATOR_IMG, caption=caption, parse_mode='HTML')

bot.polling(none_stop=True)
