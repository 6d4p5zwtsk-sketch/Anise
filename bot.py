import html
import json
import logging
import os

from telegram import (
    KeyboardButton,
    ReplyKeyboardMarkup,
    Update,
    WebAppInfo,
)
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("anise-bot")

BOT_TOKEN = os.environ["BOT_TOKEN"]
ADMIN_CHAT_ID = int(os.environ["ADMIN_CHAT_ID"])
WEB_APP_URL = os.getenv(
    "WEB_APP_URL",
    "https://6d4p5zwtsk-sketch.github.io/Anise/",
)

# Demo prices must be replaced with Anise's approved menu before accepting orders.
CATALOG = {
    1: ("Anise latte", 32000),
    2: ("Café crème", 26000),
    3: ("Croissant au beurre", 28000),
    4: ("Parij nonushtasi", 69000),
    5: ("Raspberry éclair", 35000),
    6: ("Crème brûlée", 38000),
}


def menu_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Menyu", web_app=WebAppInfo(url=WEB_APP_URL))]],
        resize_keyboard=True,
        is_persistent=True,
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "Anise kafesiga xush kelibsiz! ☕🌷\n"
        "Parij kayfiyatidagi qahva, yangi pishiriqlar va shirinliklar — "
        "buyurtma berish uchun “Menyu”ni bosing.",
        reply_markup=menu_keyboard(),
    )


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "Menyuni ochish uchun pastdagi “Menyu” tugmasini bosing. 🌷",
        reply_markup=menu_keyboard(),
    )


async def receive_order(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    try:
        order = json.loads(message.web_app_data.data)
        name = str(order.get("name", "")).strip()[:100]
        phone = str(order.get("phone", "")).strip()[:50]
        note = str(order.get("note", "")).strip()[:500]
        requested_items = order.get("items", [])

        if not name or not phone or not isinstance(requested_items, list):
            raise ValueError("missing customer details or items")

        lines = []
        total = 0
        for item in requested_items[:30]:
            product_id = int(item["id"])
            quantity = max(1, min(int(item["quantity"]), 99))
            product_name, unit_price = CATALOG[product_id]
            total += unit_price * quantity
            lines.append(
                f"• {html.escape(product_name)} × {quantity} — "
                f"{unit_price * quantity:,} so‘m"
            )

        if not lines:
            raise ValueError("empty order")

    except (json.JSONDecodeError, KeyError, TypeError, ValueError):
        await message.reply_text(
            "Buyurtma ma’lumotida xatolik bor. Iltimos, menyudan qayta yuboring.",
            reply_markup=menu_keyboard(),
        )
        return

    customer = html.escape(name)
    escaped_phone = html.escape(phone)
    escaped_note = html.escape(note)
    order_text = (
        "🌷 <b>Anise — yangi buyurtma</b>\n\n"
        + "\n".join(lines)
        + f"\n\n<b>Jami:</b> {total:,} so‘m"
        + f"\n<b>Mijoz:</b> {customer}"
        + f"\n<b>Telefon:</b> {escaped_phone}"
        + (f"\n<b>Izoh:</b> {escaped_note}" if note else "")
    )

    await context.bot.send_message(
        chat_id=ADMIN_CHAT_ID,
        text=order_text,
        parse_mode="HTML",
    )
    await message.reply_text(
        "Buyurtmangiz Anise’ga yuborildi. Tez orada siz bilan bog‘lanamiz! ☕",
        reply_markup=menu_keyboard(),
    )


def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("menu", menu))
    app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, receive_order))
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
