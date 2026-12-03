# Anise Telegram Mini App

ANISÉ Pâtisserie — Jizzaxdagi Parij kayfiyatidagi fransuz qandolatchiligi uchun oq, mayin pushti va tillo ranglardagi buyurtma ilovasi.

## Havolalar
- Menyu: https://6d4p5zwtsk-sketch.github.io/Anise/
- Telegram Mini App: https://t.me/anisejizzax_bot?startapp
- Telegram bot: https://t.me/anisejizzax_bot
- Telegram kanal: https://t.me/jizzax_anise
- Logo: [anise-logo.svg](anise-logo.svg)

## Menyu va dizayn
Mini App’da 51 ta ichimlik, nonushta, kruassan, sendvich va desert kartalari bor. Menyu bo‘limlari va pishiriq turlarini [Safia rasmiy mahsulot katalogi](https://safiabakery.uz/en) kabi ommaviy bakery menyularidan ilhomlanib kengaytirdik; mahsulot nomlari va ANISÉ narxlari alohida ishchi namuna. Safia logotipi yoki mahsulot fotosuratlari ishlatilmagan. Mahsulot tarkibi va narxlarni ANISÉ Pâtisserie tasdiqlashi kerak.

Fon musiqasi: Émile Waldteufelning «The Sirens Waltz» asari, Pietro Deiro ijrosidagi tarixiy akkordeon yozuvi. Yozuv [Wikimedia Commons’da jamoat mulki](https://commons.wikimedia.org/wiki/File:The_Sirens_Waltz_(op._154)_(1878).ogg) sifatida berilgan. Mini App musiqa ijrosini boshlashga urinadi; Telegram yoki brauzer avto-ijroni bloklasa, foydalanuvchi yuqoridagi ♫ tugmasini bosib yoqadi. Fon va taom rasmlari Unsplash manbalaridan olinadi.

## Buyurtma oqimi
Mijoz savatga mahsulot qo‘shadi, olib ketish yoki yetkazib berishni tanlaydi, ism, telefon va zarur bo‘lsa manzilini yuboradi. Bot jami narxni o‘z katalogidan qayta hisoblaydi va admin buyurtmani qabul qilish/holatini belgilash tugmalarini ko‘radi.

## AI menyu maslahatchisi
Botdagi «🤖 AI menyu maslahatchisi» tugmasi mijozga menyudan mahsulot tavsiya qiladi. AI tarkib va allergenlarni taxmin qilmaydi, buyurtma yoki to‘lov qabul qilmaydi. Foydalanuvchi savollari javob tayyorlash uchun OpenAI API’ga yuboriladi; mijozga shaxsiy ma’lumot yubormaslik eslatiladi. AI uchun hostingda `OPENAI_API_KEY` maxfiy sozlamasi talab qilinadi. Standart model `gpt-6-luna`; `OPENAI_MODEL` bilan almashtirish mumkin. API’dan foydalanish model token sarfiga qarab hisoblanadi. Kalit qo‘yilmaguncha tugma tayyorlanayotganini bildiradi.

## Hosting
Bot kodi bot.py doimiy ishlaydigan Python hostingda ishlashi kerak. Maxfiy hosting sozlamalari:
- BOT_TOKEN — BotFather’dan olingan amaldagi token.
- ADMIN_CHAT_ID — buyurtma boradigan admin chat ID. Botga /start va /id yuborilgach olinadi.
- WEB_APP_URL — ixtiyoriy; standart qiymat GitHub Pages manzili.
- OPENAI_API_KEY — AI maslahatchisi uchun OpenAI API kaliti; GitHub yoki ochiq chatga yozmang.
- OPENAI_MODEL — ixtiyoriy; standart model `gpt-6-luna`.

Tokenni GitHub, kanal yoki chatga joylamang. GitHub Pages Mini App’ni tarqatadi; Telegram bot serveri hostingda alohida va uzluksiz ishlashi zarur.
