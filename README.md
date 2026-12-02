# Anise Telegram Mini App

Parij kayfiyatidagi Anise kafe uchun pushti va tillo ranglardagi buyurtma ilovasi.

## Havolalar
- Menyu: https://6d4p5zwtsk-sketch.github.io/Anise/
- Telegram bot: https://t.me/anisejizzax_bot
- Telegram kanal: https://t.me/jizzax_anise
- Logo: [anise-logo.svg](anise-logo.svg)
- Kanal matnlari: [telegram-channel-copy.md](telegram-channel-copy.md)

## Buyurtma oqimi
Mijoz mahsulotlarni savatga qo‘shadi, olib ketish yoki yetkazib berishni tanlaydi, ism va telefonini, yetkazishda manzilini yuboradi. Bot narxlarni o‘z katalogidan qayta hisoblaydi. Admin yangi buyurtma va mijoz ma’lumotlarini oladi. Admin tugmalari buyurtma holatini mijozga xabar qiladi.

## Hali kerak bo‘ladigan ishga tushirish sozlamalari
Bot kodi bot.py doimiy ishlaydigan Python hostingda ishlashi kerak. Maxfiy hosting sozlamalari:
- BOT_TOKEN — BotFather’dan olingan joriy token.
- ADMIN_CHAT_ID — buyurtma boradigan admin chat ID. Admin botga /start, keyin /id yuborib ID sini oladi.
- WEB_APP_URL — ixtiyoriy, standart qiymat yuqoridagi GitHub Pages manzili.

Tokenni GitHub, kanal yoki chatga joylamang. Hozirgi repository o‘zgarishlari statik GitHub Pages’ga avtomatik tarqaladi; Python bot serveri esa hostingga alohida o‘rnatilishi lozim.

## Kanalga Mini App tugmasi
Botning shaxsiy chatidagi “Menyu” tugmasi mavjud mini ilovani ochadi. Kanal postidagi bitta tugmadan Telegram ichida to‘g‘ridan-to‘g‘ri Mini App ochilishi uchun BotFather’da asosiy Mini App’ni ro‘yxatdan o‘tkazish va shundan keyin https://t.me/anisejizzax_bot/<app-short-name>?startapp=channel havolasini ishlatish kerak. Kanal uchun taklif qilingan bio, post va logo telegram-channel-copy.md faylida.

## Muhim
Menyu mahsulotlari va narxlari hozircha namuna qiymatlar; kafening haqiqiy tasdiqlangan menyusi bilan almashtirish kerak.
