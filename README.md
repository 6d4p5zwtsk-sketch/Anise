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

Mini App musiqa uchun Emilio Piano va Lucie ijrosidagi [«Maison» rasmiy YouTube videosini](https://www.youtube.com/watch?v=VNLrCWCv38Y) ko‘rinadigan pleyer ichida avtomatik boshlashga va takrorlashga urinadi. Musiqa tugmasi olib tashlangan. Brauzer yoki Telegram ovozli avtoijroni cheklasa, pleyer ichidagi boshqaruvdan foydalanish kerak bo‘lishi mumkin; YouTube qoidalariga ko‘ra pleyer yashirilmaydi. Video YouTube’dan ko‘rsatiladi, audio fayli ko‘chirib repoga yuklanmagan. YouTube pleyeri ochilganda YouTube bilan ayrim texnik ma’lumotlar ulashilishi mumkin. Fon va taom rasmlari Unsplash manbalaridan olinadi.

## Buyurtma oqimi
Mijoz savatga mahsulot qo‘shadi, olib ketish yoki yetkazib berishni tanlaydi, ism, telefon va zarur bo‘lsa manzilini yuboradi. Bot jami narxni o‘z katalogidan qayta hisoblaydi va admin buyurtmani qabul qilish/holatini belgilash tugmalarini ko‘radi. Admin chat ID sozlanmaguncha bot menyu va /id buyrug‘ini ishlatadi, buyurtmani esa vaqtincha qabul qilmaydi.

## AI menyu maslahatchisi
Botdagi «🤖 AI menyu maslahatchisi» tugmasi mijozga menyudan mahsulot tavsiya qiladi. AI tarkib va allergenlarni taxmin qilmaydi, buyurtma yoki to‘lov qabul qilmaydi. Foydalanuvchi savollari javob tayyorlash uchun OpenAI API’ga yuboriladi; mijozga shaxsiy ma’lumot yubormaslik eslatiladi. AI uchun `OPENAI_API_KEY` maxfiy sozlamasi kerak. Standart model `gpt-6-luna`; `OPENAI_MODEL` bilan almashtirish mumkin. API’dan foydalanish model token sarfiga qarab hisoblanadi. Kalit kiritilmasa AI maslahatchisi ishlamaydi.

## Bepul hosting: Oracle Cloud Always Free
Botni Oracle’ning Always Free VM serverida doimiy ishlatish mumkin. Oracle bepul resurslar uchun karta orqali hisobni tekshirishi mumkin; bepul serverlar hududda vaqtincha tugab qolishi, ayrim uzoq vaqt juda kam ishlatilgan VM’lar esa Oracle tomonidan olib qo‘yilishi mumkin. Always Free limitidan oshadigan xizmatlarni tanlamang.

1. [Oracle Cloud Free Tier](https://www.oracle.com/cloud/free/) hisobini ochib, VM yarating. Ubuntu tasvirini, Always Free deb belgilangan shaklni va hisobingizning asosiy hududini tanlang.
2. VM’ga SSH orqali kiring. Quyidagi buyruqlarni ketma-ket bajaring:

```bash
sudo apt-get update
sudo apt-get install -y curl
curl -fsSL -o /tmp/anise-oracle-install.sh https://raw.githubusercontent.com/6d4p5zwtsk-sketch/Anise/main/deploy/oracle/install.sh
sudo bash /tmp/anise-oracle-install.sh
```

3. O‘rnatish vaqtida BotFather’da yangilangan, **yangi** bot tokenini kiriting. Eski token chatda oshkor bo‘lgan. OpenAI API kaliti ixtiyoriy; kiritilmasa AI tugmasi javob bermaydi.
4. O‘rnatilgach Telegram’da botga `/start`, so‘ng `/id` yuboring. VM terminalida `sudo anise-set-admin-id` buyrug‘ini bajarib, bot ko‘rsatgan ID’ni kiriting. Shundan keyin yangi buyurtmalar adminga yuboriladi.

Maxfiy qiymatlar faqat VM’dagi `/etc/anise-bot.env` faylida root va bot foydalanuvchisi uchun himoyalangan holda saqlanadi. Ularni GitHub’ga yoki ochiq chatga kiritmang. Bot kompyuter/server qayta yoqilganda avtomatik ishga tushadi. Holatini `sudo systemctl status anise-bot`, loglarini `sudo journalctl -u anise-bot -f` bilan ko‘ring.

## Pullik muqobil
Render’da doimiy worker uchun [render.yaml](render.yaml) ham bor. U bepul emas. Render bepul web xizmatlari 15 daqiqa trafik bo‘lmasa uxlaydi; bot uchun doimiy worker vazifasini bajarmaydi. [Render bepul tarif cheklovlari](https://render.com/docs/free).
