# Task Scheduler da PDF Bot ni Doimiy Ishga Tushirish

## ⚡ TEZKOR YO'L (1-2 daqiqa)

### **Qadami 1: PowerShell Admin sifatida oching**
1. Windows tugmasiga bosing
2. `PowerShell` qidiring
3. **Run as administrator** (O'ng klik → Run as administrator)

### **Qadami 2: Script bajarib setup qiling**
PowerShell ning da yozib enter bosing:
```powershell
cd C:\Users\HP\Desktop\pdf_bot
powershell -ExecutionPolicy Bypass -File setup_scheduler.ps1
```

### **Qadami 3: Tayyor!**
Kompyuteri qayta yoqing, bot avtomatik ishga tushadi ✅

---

## 🔧 MANUAL YO'L (Agar script ishlamasa)

### **1-qadam: Task Scheduler oching**
- Windows tugmasiga bosing
- "Task Scheduler" qidiring
- Enter bosing

### **2-qadam: Task yaratish**
1. **"Create Basic Task"** ni bosing (o'ng tomonda)
2. **Name**: `PDF Bot`
3. **Description**: `Rasm to PDF bot - auto start`
4. **Next**

### **3-qadam: Trigger**
1. **"At startup"** tanglang
2. **Next**

### **4-qadam: Action**
1. **Action**: "Start a program" tanglang
2. **Program/script**: 
```
C:\Users\HP\Desktop\pdf_bot\run_bot.bat
```
3. **Start in (optional)**:
```
C:\Users\HP\Desktop\pdf_bot
```
4. **Next**

### **5-qadam: Finish**
- **Finish** ni bosing
- Kompyuteri qayta yoqing

---

## ✅ TEKSHIRISH

### Bot ishayaptimi?
```bash
# Terminal oching
cd C:\Users\HP\Desktop\pdf_bot
python main.py
```

### Task o'rnnatilganmi?
PowerShell da:
```powershell
Get-ScheduledTask -TaskName "PDF Bot*"
```

### Task ni boshlanish:
```powershell
Start-ScheduledTask -TaskName "PDF Bot*"
```

### Task ni to'xtatish:
```powershell
Stop-ScheduledTask -TaskName "PDF Bot*"
```

---

## 🛑 MUAMMOLAR

**❌ Script ishlamasa:**
- Admin sifatida PowerShell oching
- Quyidagini bajaring:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**❌ Bot ishlamasa:**
1. run_bot.bat ni qo'lda bajaring (desktop dan)
2. Xatolarni ko'ring
3. config.py da BOT_TOKEN tekshiring

**❌ Task Scheduler da ko'rinmasa:**
1. Admin sifatida CMD oching
2. schtasks /query /tn "PDF Bot*" yozib bosing

---

## 📝 NOTES

- Bot har 10 soniyadan keyin qayta boshlaydi (xatolik bo'lganda)
- Kompyuter yonganida avtomatik ishga tushadi
- Telegram da ishlaydi 24/7
