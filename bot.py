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

# Demo menu. Replace names and prices with Anise's approved current menu.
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
