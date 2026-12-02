# Anise Telegram Mini App

Parij kayfiyatidagi Anise kafe uchun pushti va tillo ranglardagi Telegram buyurtma Mini App prototipi.

## Fayllar
- index.html — mobil menyu, kategoriya filtrlari, savat va buyurtma formasi.
- bot.py — Telegram bot: Mini App’dan kelgan buyurtmani qabul qiladi va sozlangan admin chatiga yuboradi.
- GitHub Actions workflow — GitHub Pages’ga avtomatik joylaydi.

> Hozirgi menyu, narxlar, ish vaqti va taom rasmlari namuna. Ishga tushirishdan avval haqiqiy ma’lumotlarga almashtiring.

## Mini App sahifasini ochish
Repo Settings → Pages → Source: GitHub Actions. Workflow push’dan so‘ng Pages sayti nashr etiladi. URL odatda https://6d4p5zwtsk-sketch.github.io/Anise/ bo‘ladi.

## Botni sozlash
1. BotFather’da botni yarating va Web App URL’ni bot menyusiga biriktiring: /mybots → bot → Bot Settings → Menu Button → Configure menu button.
2. Botni doimiy ishlaydigan Python hostga joylang. Kerakli maxfiy muhit o‘zgaruvchilari: BOT_TOKEN va ADMIN_CHAT_ID.
3. ADMIN_CHAT_ID ni botga /start yuborgan adminning Telegram chat ID’si bilan belgilang.
4. Dependencies: pip install -r requirements.txt; ishga tushirish: python bot.py.
5. Bot tokenini hech qachon kodga, commitga yoki chatga qo‘shmang. Uni hosting sozlamalarida secret sifatida saqlang.

BotFather’ga Telegram Mini App URL’ni Menu Button/Web App sifatida kiritish kerak. Bot o‘zi mustaqil ishlashi uchun host doim online bo‘lishi shart; GitHub Pages faqat frontend’ni host qiladi.


## Telegram bot maxfiyligi
Bot tokeni faqat bot ishlaydigan hostingdagi maxfiy environment setting’da BOT_TOKEN nomi bilan saqlansin. ADMIN_CHAT_ID ham shu hosting sozlamasida belgilanadi.


Mini App manbasini GitHub Pages’da GitHub Actions qilib tanlang. Har bir main commit saytni avtomatik qayta joylaydi.
