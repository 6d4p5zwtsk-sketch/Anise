import json
import logging
import os
from html import escape

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

logging.basicConfig(level=logging.INFO)
BOT_TOKEN = os.environ["BOT_TOKEN"]
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Anise kafesiga xush kelibsiz! Buyurtma berish uchun menyu tugmasini bosing. 🌷")

async def receive_order(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    raw = update.effective_message.web_app_data.data
    try:
        order = json.loads(raw)
        name = escape(str(order.get("name", "Mijoz"))[:100])
        phone = escape(str(order.get("phone", "—"))[:50])
        note = escape(str(order.get("note", ""))[:500])
        items = order.get("items", [])
        if not isinstance(items, list) or not items:
            raise ValueError("empty order")
        lines, total = [], 0
        for item in items[:30]:
            title = escape(str(item.get("name", "Taom"))[:100])
            qty = max(1, min(int(item.get("quantity", 1)), 99))
            price = max(0, min(int(item.get("price", 0)), 100_000_000))
            total += qty * price
            lines.append(f"• {title} × {qty} — {qty * price:,} so‘m")
    except (ValueError, TypeError, json.JSONDecodeError):
        await update.effective_message.reply_text("Buyurtma ma’lumotini o‘qiy olmadim. Iltimos, qayta yuboring.")
        return
    message = ("🌷 <b>Anise — yangi buyurtma</b>\\n\\n" + "\\n".join(lines) + f"\\n\\n<b>Jami:</b> {total:,} so‘m\\n<b>Mijoz:</b> {name}\\n<b>Telefon:</b> {phone}" + (f"\\n<b>Izoh:</b> {note}" if note else ""))
    if ADMIN_CHAT_ID:
        await context.bot.send_message(chat_id=int(ADMIN_CHAT_ID), text=message, parse_mode="HTML")
    await update.effective_message.reply_text("Buyurtmangiz Anise’ga yuborildi. Rahmat! ☕")

def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, receive_order))
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
