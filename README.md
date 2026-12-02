# Anise Telegram Mini App

ANISÉ — Jizzaxdagi Parij kayfiyatidagi kafe uchun oq, mayin pushti va tillo ranglardagi buyurtma ilovasi.

## Havolalar
- Menyu: https://6d4p5zwtsk-sketch.github.io/Anise/
- Telegram Mini App: https://t.me/anisejizzax_bot?startapp
- Telegram bot: https://t.me/anisejizzax_bot
- Telegram kanal: https://t.me/jizzax_anise
- Logo: [anise-logo.svg](anise-logo.svg)

## Menyu va dizayn
Mini App’da 51 ta ichimlik, nonushta, kruassan, sendvich va desert kartalari bor. Menyu bo‘limlari va pishiriq turlarini [Safia Cafe & Bakery rasmiy katalogi](https://safiabakery.uz/en) kabi ommaviy bakery menyularidan ilhomlanib kengaytirdik; mahsulot nomlari va Anise narxlari alohida ishchi namuna. Safia logotipi yoki mahsulot fotosuratlari ishlatilmagan. Mahsulot tarkibi va ko‘rsatilgan narxlarni Anise tasdiqlashi kerak.

Sayt yuklanganda mayin, original Web Audio musette-uslubidagi instrumental ohangni boshlashga urinadi. Telegram yoki brauzer ovozni avtomatik qo‘ymasa, foydalanuvchi yuqoridagi ♫ tugmasini bir marta bosib yoqadi. Fon fotosuratlari va taom rasmlari Unsplash manbalaridan olinadi.

## Buyurtma oqimi
Mijoz savatga mahsulot qo‘shadi, olib ketish yoki yetkazib berishni tanlaydi, ism, telefon va zarur bo‘lsa manzilini yuboradi. Bot jami narxni o‘z katalogidan qayta hisoblaydi va admin buyurtmani qabul qilish/holatini belgilash tugmalarini ko‘radi.

## Hosting
Bot kodi bot.py doimiy ishlaydigan Python hostingda ishlashi kerak. Maxfiy hosting sozlamalari:
- BOT_TOKEN — BotFather’dan olingan amaldagi token.
- ADMIN_CHAT_ID — buyurtma boradigan admin chat ID. Botga /start va /id yuborilgach olinadi.
- WEB_APP_URL — ixtiyoriy; standart qiymat GitHub Pages manzili.

Tokenni GitHub, kanal yoki chatga joylamang. GitHub Pages Mini App’ni tarqatadi; Telegram bot serveri hostingda alohida va uzluksiz ishlashi zarur.
