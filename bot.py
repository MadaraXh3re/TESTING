import telebot
import random
from telebot import types

BOT_TOKEN = "8526885322:AAHXqHDHWgFA9hpLPYl6inw8ftfVxZKNrV8"
ADMIN_ID = 7247645931
CHANNEL_ID = -1003354190829

bot = telebot.TeleBot(BOT_TOKEN)
deals = {}

# ---------- START ----------
@bot.message_handler(commands=['start'])
def start(message):
    text = (
        "==============================\n"
        "WELCOME TO RYZEN ESCROW BOT\n"
        "==============================\n"
        "ALWAYS TRUSTED AND SAFE DEALS WITH RYZEN ESCROW\n\n"
        "OWNER - @RYZEN_HEREE\n"
        "MAIN ESCROW - @RYZEN_ESCROW\n"
        "PROOFS - @RYZEN_ESCROW_DEALS\n"
        "VERIFIED ESCROWER - @RYZEN_ESCROWERS\n"
        "=============================="
    )

    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton(
            text="RYZEN FF STORE",
            url="https://t.me/+AxbqX3tdkj1hNWNl"
        ),
        types.InlineKeyboardButton(
            text="RYZEN ESCROW",
            url="https://t.me/RYZEN_ESCROW"
        ),
        types.InlineKeyboardButton(
            text="RYZEN ESCROW PROOFS",
            url="https://t.me/RYZEN_ESCROW_DEALS"
        )
    )

    bot.send_message(message.chat.id, text, reply_markup=markup)

# ---------- ADD DEAL ----------
@bot.message_handler(commands=['add'])
def add_deal(message):
    if not message.reply_to_message:
        bot.reply_to(message, "Reply to buyer message and use /add <amount>")
        return

    try:
        amount = message.text.split()[1]
    except:
        bot.reply_to(message, "Usage: /add <amount>")
        return

    buyer = message.reply_to_message.from_user.username
    seller = message.from_user.username
    escrower = message.from_user.username

    deal_id = random.randint(100000, 999999)

    deals[str(deal_id)] = {
        "buyer": buyer,
        "seller": seller,
        "escrower": escrower,
        "amount": amount,
        "status": "ACTIVE"
    }

    bot.send_message(
        message.chat.id,
        f"PAYMENT RECEIVED\n\n"
        f"Buyer: @{buyer}\n"
        f"Seller: @{seller}\n"
        f"Amount: {amount}\n"
        f"Escrow: @{escrower}\n\n"
        f"Deal ID: {deal_id}\n"
        f"Status: ACTIVE\n"
        f"Continue your deal"
    )

# ---------- DONE ----------
@bot.message_handler(commands=['done'])
def done_deal(message):
    deal_id = message.text.replace("/done", "").strip()
    if deal_id not in deals:
        bot.reply_to(message, "Deal not found")
        return

    deal = deals[deal_id]
    deal["status"] = "DONE"

    text = (
        f"DEAL RELEASE DONE\n\n"
        f"Deal ID: {deal_id}\n"
        f"Buyer: @{deal['buyer']}\n"
        f"Seller: @{deal['seller']}\n"
        f"Amount: {deal['amount']}\n"
        f"Escrow: @{deal['escrower']}"
    )

    bot.send_message(message.chat.id, text)
    bot.send_message(CHANNEL_ID, text)

# ---------- CLOSE ----------
@bot.message_handler(commands=['close'])
def close_deal(message):
    if message.from_user.id != ADMIN_ID:
        return

    deal_id = message.text.replace("/close", "").strip()
    if deal_id not in deals:
        bot.reply_to(message, "Deal not found")
        return

    deal = deals[deal_id]
    deal["status"] = "CLOSED"

    text = (
        f"DEAL REFUND DONE\n\n"
        f"Deal ID: {deal_id}\n"
        f"Buyer: @{deal['buyer']}\n"
        f"Seller: @{deal['seller']}\n"
        f"Amount: {deal['amount']}\n"
        f"Escrow: @{deal['escrower']}"
    )

    bot.send_message(message.chat.id, text)
    bot.send_message(CHANNEL_ID, text)

# ---------- STATUS ----------
@bot.message_handler(commands=['status'])
def status_deal(message):
    deal_id = message.text.replace("/status", "").strip()
    if deal_id not in deals:
        bot.reply_to(message, "Deal not found")
        return

    deal = deals[deal_id]

    bot.send_message(
        message.chat.id,
        f"Deal ID: {deal_id}\n"
        f"Buyer: @{deal['buyer']}\n"
        f"Seller: @{deal['seller']}\n"
        f"Amount: {deal['amount']}\n"
        f"Escrow: @{deal['escrower']}\n"
        f"Status: {deal['status']}"
    )

print("Bot is running...")
bot.infinity_polling()
