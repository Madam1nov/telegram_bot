# 📸 Rasm to PDF Bot

Bu Telegram bot foydalanuvchi jo'natgan suratlarni to'plab PDF fayliga aylantiradi.

## ✨ Xususiyatlar

- 📸 Bir nechta suratlarni qabul qilish
- 📄 Suratlardan PDF yaratish
- 📥 Tayyor PDF faylini yuklab olish
- 🗑️ Suratlarni o'chirish imkoniyati

## 🚀 O'rnatish

### 1. Python o'rnatashuvi
Python 3.8+ o'rnatilganligini tekshiring:
```bash
python --version
```

### 2. Loyihani yuklab olish
```bash
git clone <repository_url>
cd pdf_bot
```

### 3. Kerakli kutubxonalarni o'rnatish
```bash
pip install -r requirements.txt
```

### 4. Bot tokeni olish
1. Telegram da @BotFather ga murojaat qiling
2. `/newbot` buyrug'ini ishlating
3. Bot nomi va username berish
4. Olingan tokeni `config.py` faylida `BOT_TOKEN` o'rniga qo'ying

### 5. Botni ishga tushirish
```bash
python main.py
```

## 📖 Qo'llanma

1. Botni /start buyrug'i bilan boshlang
2. Bir nechta suratlarni yuboring
3. `/create_pdf` buyrug'ini ishlating
4. PDF faylini yuklab oling

## 🎮 Buyruqlar

- `/start` - Bot boshlanadi
- `/create_pdf` - Suratlardan PDF yaratadi
- `/cancel` - Barcha suratlarni o'chiradi
- `/help` - Yordam

## 📁 Loyiha Tuzilishi

```
pdf_bot/
├── main.py           # Asosiy bot kodi
├── config.py         # Konfiguratsiya
├── requirements.txt  # Kutubxonalar
├── downloads/        # Saqlangan suratlar
├── pdfs/            # Yaratilgan PDF fayllar
└── README.md        # Bu fayl
```

## ⚙️ Xatoliklarni Bartaraf Etish

### Token hato
```
Bot token noto'g'ri! config.py faylini tekshiring.
```
**Yechim**: @BotFather dan to'g'ri tokenni oling.

### Suratlar saqlanmaydi
```
PermissionError: [Errno 13] Permission denied
```
**Yechim**: Papkalar uchun ruxsat berilganligini tekshiring.

## 📦 Talablar

- Python 3.8+
- python-telegram-bot 20.5+
- Pillow 10.1.0+
- PyPDF2 4.0.1+

## 📝 Litsenziya

MIT

## 👨‍💻 Muallif

Created with ❤️

---

**Savollar bo'lsa:** Masalalarni (issues) ochashunga o'tkazing yoki PR pulingiz!
