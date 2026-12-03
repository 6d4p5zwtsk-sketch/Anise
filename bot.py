import html
import json
import logging
import os
import uuid

from telegram import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
    Update,
    WebAppInfo,
)
from telegram.ext import (
    Application,
    CallbackQueryHandler,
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
    "WEB_APP_URL", "https://6d4p5zwtsk-sketch.github.io/Anise/"
)

# Working draft menu: Anise must confirm products and prices before accepting live orders.
CATALOG = {
    1: ("Espresso", 18000),
    2: ("Americano", 22000),
    3: ("Cappuccino", 29000),
    4: ("Café latte", 32000),
    5: ("Flat white", 33000),
    6: ("Mocha", 35000),
    7: ("Vanilli raf", 36000),
    8: ("Muzli latte", 34000),
    9: ("Muzli karamel qahva", 37000),
    10: ("Malinali limonad", 29000),
    11: ("Shaftolili muzli choy", 27000),
    12: ("Kruassan klassik", 24000),
    13: ("Shokoladli kruassan", 29000),
    14: ("Bodomli kruassan", 32000),
    15: ("Pista kruassan", 36000),
    16: ("Dolchinli bulochka", 25000),
    17: ("Parij nonushtasi", 59000),
    18: ("Omelet & kruassan", 54000),
    19: ("Avokado tost", 49000),
    20: ("Granola & yogurt", 42000),
    21: ("Croque-monsieur", 52000),
    22: ("Tovuq sendvichi", 49000),
    23: ("Sabzavotli quiche", 44000),
    24: ("Vanilli éclair", 32000),
    25: ("Malinali tartlet", 34000),
    26: ("Makaron — 3 dona", 39000),
    27: ("Crème brûlée", 36000),
    28: ("Shokoladli fondan", 39000),
    29: ("Brownie noix", 29000),
    30: ("San-Sebastian klassik", 39000),
    31: ("San-Sebastian shokolad", 42000),
    32: ("New York chizkeyk", 39000),
    33: ("Lotus chizkeyk", 43000),
    34: ("Malinali shokolad tort", 47000),
    35: ("Mille-feuille", 42000),
    36: ("Asalli tort", 39000),
    37: ("Red velvet", 42000),
    38: ("Bento tort", 99000),
    39: ("Malinali bulochka", 23000),
    40: ("Olmali bulochka", 22000),
    41: ("Ko‘knorli bulochka", 22000),
    42: ("O‘rik-bodomli bulochka", 25000),
    43: ("Gilosli bulochka", 24000),
    44: ("Vatrushka", 22000),
    45: ("Yong‘oqli qatlama", 26000),
    46: ("Rezavorli kruassan", 31000),
    47: ("Tiramisu chizkeyk", 42000),
    48: ("Apelsin-passion chizkeyk", 44000),
    49: ("Oreo chizkeyk", 42000),
    50: ("Asalli chizkeyk", 41000),
    51: ("Shokoladli chizkeyk", 42000),
}


def menu_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        [[KeyboardButton("Menyu", web_app=WebAppInfo(url=WEB_APP_URL))]],
        resize_keyboard=True,
        is_persistent=True,
    )


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "ANISÉ Pâtisserie’ga xush kelibsiz! ☕🌷\n"
        "Parij kayfiyatidagi qahva, yangi pishiriqlar va shirinliklar. "
        "Buyurtma uchun pastdagi “Menyu” tugmasini bosing.",
        reply_markup=menu_keyboard(),
    )


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        "Menyuni ochish uchun pastdagi “Menyu” tugmasini bosing. 🌷",
        reply_markup=menu_keyboard(),
    )


async def my_id(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(
        f"Sizning Telegram chat ID: <code>{update.effective_chat.id}</code>\n"
        "Bu raqamni bot hostingidagi ADMIN_CHAT_ID maxfiy sozlamasiga kiriting.",
        parse_mode="HTML",
    )


def order_keyboard(chat_id: int, ref: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton("✅ Qabul qilindi", callback_data=f"st|accepted|{chat_id}|{ref}"),
                InlineKeyboardButton("👩‍🍳 Tayyorlanmoqda", callback_data=f"st|preparing|{chat_id}|{ref}"),
            ],
            [
                InlineKeyboardButton("☕ Tayyor", callback_data=f"st|ready|{chat_id}|{ref}"),
                InlineKeyboardButton("🏁 Yakunlandi", callback_data=f"st|done|{chat_id}|{ref}"),
            ],
        ]
    )


async def receive_order(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    message = update.effective_message
    try:
        order = json.loads(message.web_app_data.data)
        if not isinstance(order, dict):
            raise ValueError("order must be an object")
        name = str(order.get("name", "")).strip()[:100]
        phone = str(order.get("phone", "")).strip()[:50]
        note = str(order.get("note", "")).strip()[:500]
        fulfillment = order.get("fulfillment", "pickup")
        address = str(order.get("address", "")).strip()[:300]
        requested_items = order.get("items", [])

        if not name or not phone or fulfillment not in {"pickup", "delivery"}:
            raise ValueError("missing customer details or invalid fulfillment")
        if fulfillment == "delivery" and not address:
            raise ValueError("missing delivery address")
        if not isinstance(requested_items, list):
            raise ValueError("items must be a list")

        lines = []
        total = 0
        for item in requested_items[:30]:
            product_id = int(item["id"])
            quantity = int(item["quantity"])
            if quantity < 1 or quantity > 99:
                raise ValueError("invalid quantity")
            product_name, unit_price = CATALOG[product_id]
            line_total = unit_price * quantity
            total += line_total
            lines.append(
                f"• {html.escape(product_name)} × {quantity} — {line_total:,} so‘m"
            )
        if not lines:
            raise ValueError("empty order")
    except (json.JSONDecodeError, KeyError, TypeError, ValueError):
        await message.reply_text(
            "Buyurtma ma’lumotida xatolik bor. Iltimos, menyudan qayta yuboring.",
            reply_markup=menu_keyboard(),
        )
        return

    user = update.effective_user
    username = f"@{user.username}" if user and user.username else "ko‘rsatilmagan"
    ref = uuid.uuid4().hex[:8].upper()
    method = "Yetkazib berish" if fulfillment == "delivery" else "Olib ketish"
    customer_lines = [
        "🌷 <b>Anise — yangi buyurtma</b>",
        f"<b>Buyurtma:</b> #{ref}",
        "",
        *lines,
        f"\n<b>Jami:</b> {total:,} so‘m",
        f"<b>Turi:</b> {method}",
        f"<b>Mijoz:</b> {html.escape(name)} ({html.escape(username)})",
        f"<b>Telefon:</b> {html.escape(phone)}",
    ]
    if address:
        customer_lines.append(f"<b>Manzil:</b> {html.escape(address)}")
    if note:
        customer_lines.append(f"<b>Izoh:</b> {html.escape(note)}")

    await context.bot.send_message(
        chat_id=ADMIN_CHAT_ID,
        text="\n".join(customer_lines),
        parse_mode="HTML",
        reply_markup=order_keyboard(update.effective_chat.id, ref),
    )
    await message.reply_text(
        f"Buyurtmangiz Anise’ga yuborildi! ☕\nRaqami: #{ref}\n"
        "Holati bot orqali sizga xabar qilinadi.",
        reply_markup=menu_keyboard(),
    )


async def update_order_status(
    update: Update, context: ContextTypes.DEFAULT_TYPE
) -> None:
    query = update.callback_query
    if not query or query.message.chat_id != ADMIN_CHAT_ID:
        if query:
            await query.answer("Bu buyurtma tugmasidan faqat admin foydalanadi.", show_alert=True)
        return

    _, status, customer_chat_id, ref = query.data.split("|", 3)
    updates = {
        "accepted": ("✅ Buyurtmangiz Anise tomonidan qabul qilindi.", "✅ Qabul qilindi"),
        "preparing": ("👩‍🍳 Buyurtmangiz tayyorlanmoqda.", "👩‍🍳 Tayyorlanmoqda"),
        "ready": ("☕ Buyurtmangiz tayyor! Anise bilan bog‘laning.", "☕ Tayyor"),
        "done": ("🌷 Buyurtmangiz yakunlandi. Anise’ni tanlaganingiz uchun rahmat!", "🏁 Yakunlandi"),
    }
    if status not in updates:
        await query.answer("Buyurtma holati topilmadi.", show_alert=True)
        return
    customer_message, label = updates[status]
    await context.bot.send_message(chat_id=int(customer_chat_id), text=f"{customer_message}\n#{ref}")
    await query.answer("Mijozga xabar yuborildi.")
    await query.edit_message_reply_markup(reply_markup=None)
    await context.bot.send_message(
        chat_id=ADMIN_CHAT_ID,
        text=f"Buyurtma #{ref} holati: {label}",
    )


def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("menu", menu))
    app.add_handler(CommandHandler("id", my_id))
    app.add_handler(MessageHandler(filters.StatusUpdate.WEB_APP_DATA, receive_order))
    app.add_handler(CallbackQueryHandler(update_order_status, pattern=r"^st\|"))
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
