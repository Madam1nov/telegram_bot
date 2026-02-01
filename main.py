import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes, ConversationHandler
from PIL import Image
from PyPDF2 import PdfMerger
from config import BOT_TOKEN, IMAGES_FOLDER, PDF_FOLDER

# Conversation states
WAITING_FOR_PDF_NAME = 1

# Logni sozlash
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Papkalarni yaratish
os.makedirs(IMAGES_FOLDER, exist_ok=True)
os.makedirs(PDF_FOLDER, exist_ok=True)


# Foydalanuvchi data saqlaydigan dictionary
user_images = {}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Bot boshlanishi"""
    user_id = update.effective_user.id
    user_images[user_id] = []
    
    welcome_message = """
👋 Salom! Men rasmlari PDF qiladigan botman.

📸 Menga suratlar yuboring, men ularni to'plab PDF qilaman.

Buyon bo'lgan buyruqlar:
/start - Bot boshlanadi
/create_pdf - Suratlardan PDF yaratadi
/cancel - Barcha suratlarni o'chiradi
/help - Yordam
    """
    await update.message.reply_text(welcome_message)


async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Suratni qabul qilish"""
    user_id = update.effective_user.id
    
    if user_id not in user_images:
        user_images[user_id] = []
    
    # Eng yuqori sifat rasmini olish
    photo_file = await update.message.photo[-1].get_file()
    
    # Foydalanuvchi uchun papka yaratish
    user_folder = os.path.join(IMAGES_FOLDER, str(user_id))
    os.makedirs(user_folder, exist_ok=True)
    
    # Rasmni saqlash
    photo_path = os.path.join(user_folder, f"photo_{len(user_images[user_id]) + 1}.jpg")
    await photo_file.download_to_drive(photo_path)
    
    user_images[user_id].append(photo_path)
    
    await update.message.reply_text(
        f"✅ Rasm saqlandi! Jami saqlangan rasm: {len(user_images[user_id])}\n\n"
        f"Yana rasm yuboring yoki /create_pdf buyrugini ishlating."
    )


async def create_pdf(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Suratlardan PDF yaratishni boshlash"""
    user_id = update.effective_user.id
    
    if user_id not in user_images or len(user_images[user_id]) == 0:
        await update.message.reply_text("❌ Hech qanday rasm saqlangan emas!")
        return ConversationHandler.END
    
    await update.message.reply_text(
        f"📝 Siz {len(user_images[user_id])} ta rasm yuborangansiz.\n\n"
        f"PDF fayilini nomlasini kiriting (masalan: 'my_photos'):"
    )
    return WAITING_FOR_PDF_NAME


async def get_pdf_name(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Foydalanuvchidan PDF nomi olish va PDF yaratish"""
    user_id = update.effective_user.id
    pdf_name = update.message.text.strip()
    
    # Nomi xavfsizligini tekshirish (faqat alfanumerik va ba'zi belgilar)
    if not all(c.isalnum() or c in '-_' for c in pdf_name):
        await update.message.reply_text(
            "❌ Nomi faqat harflar, raqamlar, '-' va '_' belgilarini o'z ichiga olishi kerak.\n"
            "Qayta urinib ko'ring:"
        )
        return WAITING_FOR_PDF_NAME
    
    if len(pdf_name) == 0 or len(pdf_name) > 50:
        await update.message.reply_text(
            "❌ Nom 1 dan 50 belgiga oralig'ida bo'lishi kerak.\n"
            "Qayta urinib ko'ring:"
        )
        return WAITING_FOR_PDF_NAME
    
    try:
        await update.message.reply_text("⏳ PDF yaratilmoqda, kutib turing...")
        
        # Rasmlarni PDF qilish
        images = []
        for image_path in user_images[user_id]:
            img = Image.open(image_path)
            if img.mode != 'RGB':
                img = img.convert('RGB')
            images.append(img)
        
        # PDF saqlash
        user_pdf_folder = os.path.join(PDF_FOLDER, str(user_id))
        os.makedirs(user_pdf_folder, exist_ok=True)
        
        pdf_path = os.path.join(user_pdf_folder, f"{pdf_name}.pdf")
        
        # Agar fayl mavjud bo'lsa, nomi o'zgartiriladi
        counter = 1
        original_pdf_path = pdf_path
        while os.path.exists(pdf_path):
            pdf_path = os.path.join(user_pdf_folder, f"{pdf_name}_{counter}.pdf")
            counter += 1
        
        if images:
            images[0].save(pdf_path, save_all=True, append_images=images[1:])
        
        # PDF faylini yuborish
        with open(pdf_path, 'rb') as pdf_file:
            await update.message.reply_document(
                document=pdf_file,
                filename=os.path.basename(pdf_path),
                caption=f"✅ Sizning '{os.path.basename(pdf_path)}' PDF faylingiz tayyorini!"
            )
        
        # Suratlarni o'chirish
        user_images[user_id] = []
        await update.message.reply_text("🗑️ Saqlangan suratlar o'chirildi. Yangi suratlar yuboring!")
        
        return ConversationHandler.END
        
    except Exception as e:
        logger.error(f"PDF yaratishda xato: {e}")
        await update.message.reply_text(f"❌ Xato yuz berdi: {str(e)}\n\nQayta urinib ko'ring:")
        return WAITING_FOR_PDF_NAME


async def cancel_conversation(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Conversation bekor qilish"""
    await update.message.reply_text("❌ Bekor qilindi.")
    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Saqlangan suratlarni o'chirish"""
    user_id = update.effective_user.id
    
    if user_id in user_images:
        user_images[user_id] = []
        await update.message.reply_text("🗑️ Barcha suratlar o'chirildi!")
    else:
        await update.message.reply_text("Hech qanday rasm saqlangan emas.")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Yordam buyrug'i"""
    help_text = """
📖 Yordam:

1️⃣ Suratlarni yuboringiz (2ta yoki undan ko'p)
2️⃣ /create_pdf - rasmlardan PDF yasandi
3️⃣ Tayyor PDF faylini yuklab oling

Buyruqlar:
/start - Botni qayta boshlash
/create_pdf - PDF yaratish
/cancel - Saqlangan suratlarni o'chirish
/help - Bu xabar
    """
    await update.message.reply_text(help_text)


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Xatolarni boshqarish"""
    logger.error(f"Xato: {context.error}")


def main():
    """Botni ishga tushirish"""
    application = Application.builder().token(BOT_TOKEN).build()
    
    # ConversationHandler - PDF yaratish jarayoni
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("create_pdf", create_pdf)],
        states={
            WAITING_FOR_PDF_NAME: [
                MessageHandler(filters.TEXT & ~filters.COMMAND, get_pdf_name),
                CommandHandler("cancel", cancel_conversation),
            ]
        },
        fallbacks=[CommandHandler("cancel", cancel_conversation)],
    )
    
    # Buyruqlar
    application.add_handler(CommandHandler("start", start))
    application.add_handler(conv_handler)
    application.add_handler(CommandHandler("cancel", cancel))
    application.add_handler(CommandHandler("help", help_command))
    
    # Suratlarni qabul qilish
    application.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    
    # Xato boshqarish
    application.add_error_handler(error_handler)
    
    # Botni ishga tushirish
    print("🤖 Bot ishga tushdi...")
    application.run_polling()


if __name__ == '__main__':
    main()
