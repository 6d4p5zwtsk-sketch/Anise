# Anise Telegram Mini App

Parij kayfiyatidagi Anise kafe uchun pushti va tillo ranglardagi buyurtma ilovasi.

## Havolalar
- Menyu: https://6d4p5zwtsk-sketch.github.io/Anise/
- Telegram bot: https://t.me/anisejizzax_bot
- Telegram kanal: https://t.me/jizzax_anise
- Logo: [anise-logo.svg](anise-logo.svg)

GitHub Pages main branchidagi root papkadan nashr qilinadi.

## Buyurtma oqimi
Mijoz mahsulotlarni savatga qo‘shadi, olib ketish yoki yetkazib berishni tanlaydi va ism, telefon, zarur bo‘lsa manzilini yuboradi. Bot narxlarni serverdagi katalogdan qayta hisoblaydi. Admin yangi buyurtma, mijoz Telegram nomi va aloqa ma’lumotlarini oladi; admin tugmalari orqali qabul qilindi, tayyorlanmoqda yoki tayyor holatini mijozga yuboradi.

Bot kodi: `bot.py`. Python 3.11+ va dependencies uchun `pip install -r requirements.txt`, so‘ng `python bot.py`.

## Hosting sozlamalari
Botni doim ishlaydigan Python hostingga joylang. Maxfiy environment settings:
- `BOT_TOKEN` — BotFather’dan olingan token. GitHub/chat/kanalga hech qachon yozilmaydi.
- `ADMIN_CHAT_ID` — buyurtmalar yuboriladigan admin Telegram chat ID.
- `WEB_APP_URL` — ixtiyoriy; odatda yuqoridagi GitHub Pages manzili.

Admin botga `/start` yuboradi, `/id` orqali chat ID sini ko‘radi va shu raqamni hostingga kiritadi.

## Kanal uchun
Kanal profilida quyidagi bio ishlatish mumkin:
`☕ Anise — Jizzaxdagi Parij kayfiyati. Yangi qahva, kruassan va nafis shirinliklar. Buyurtma berish uchun “Menyuni ochish” tugmasini bosing. 🥐🌷`

Kanal postida bitta “Menyuni ochish” tugmasi botning mini ilova sahifasiga yo‘naltiradi:
https://t.me/anisejizzax_bot/app?startapp=channel

## Muhim
Menyu va narxlar hozir namuna qiymatlar; kafening tasdiqlangan menyusi bilan almashtirish kerak. Yetkazib berish narxi/vaqti botda va mini ilovada xodim tomonidan tasdiqlanishi ko‘rsatiladi.
