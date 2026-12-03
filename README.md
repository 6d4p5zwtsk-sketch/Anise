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
Bot uchun Render’da doimiy ishlaydigan Python worker sozlamasi [render.yaml](render.yaml) faylida tayyor. Render bu worker uchun hozirgi tarifda oyiga $7 oladi. [Render Blueprint’ni oching](https://dashboard.render.com/blueprint/new?repo=https://github.com/6d4p5zwtsk-sketch/Anise) va `render.yaml` ni tanlab yarating. Worker ishga tushishi uchun Render Environment bo‘limiga quyidagi maxfiy qiymatlarni kiriting:
- `BOT_TOKEN` — BotFather’dan olingan amaldagi bot tokeni.
- `ADMIN_CHAT_ID` — yangi buyurtmalar boradigan admin chat ID. Botga `/start` va `/id` yuborilgach olinadi.
- `OPENAI_API_KEY` — ixtiyoriy, AI maslahatchisi uchun. Kalitni GitHub yoki ochiq chatga yozmang.

`OPENAI_MODEL` standart holatda `gpt-6-luna`; `WEB_APP_URL` berilmasa, Mini App GitHub Pages manzilidan ochiladi. Repozitoriyga ulanganidan so‘ng yangi commitlar worker’ni avtomatik yangilaydi.

Render worker’ni ishga tushirishdan oldin bot tokenini BotFather’da yangilang: token avval chatda oshkor qilingan, shuning uchun xavfsiz emas. Yangi tokenni faqat Render’dagi maxfiy Environment qiymatiga kiriting. GitHub Pages Mini App’ni tarqatadi; Telegram bot serveri alohida hostingda doimiy ishlaydi.
