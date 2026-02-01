# Task Scheduler da PDF Bot ni o'rnatish scripti
# Admin sifatida PowerShell ishlating va shu faylni bajaring

# Task parametrlari
$taskName = "PDF Bot - Auto Start"
$taskPath = "\"
$batFilePath = "C:\Users\HP\Desktop\pdf_bot\run_bot.bat"

# Task action yaratish
$action = New-ScheduledTaskAction -Execute $batFilePath

# Trigger yaratish (Startup-da)
$trigger = New-ScheduledTaskTrigger -AtStartup

# Task sozlamasi
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -RunOnlyIfNetworkAvailable

# Task qaydnot'a
$description = "PDF Bot - Rasmlarni PDF qilish boti (doimiy ishlaydigan)"

try {
    # Agar task allaqachon mavjud bo'lsa, o'chirish
    Get-ScheduledTask -TaskName $taskName -ErrorAction Stop | Unregister-ScheduledTask -Confirm:$false
    Write-Host "Eski task o'chirildi" -ForegroundColor Green
}
catch {
    Write-Host "Eski task topilmadi (bu normal)" -ForegroundColor Yellow
}

# Yangi task yaratish
Register-ScheduledTask -TaskName $taskName `
    -Action $action `
    -Trigger $trigger `
    -Settings $settings `
    -Description $description `
    -RunLevel Highest `
    -ErrorAction Stop | Out-Null

Write-Host "===============================================" -ForegroundColor Cyan
Write-Host "✅ Task Scheduler da PDF Bot o'rnatildi!" -ForegroundColor Green
Write-Host "===============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Task nomi: $taskName" -ForegroundColor Yellow
Write-Host "Status: Kompyuter yonganida avtomatik ishga tushadi" -ForegroundColor Yellow
Write-Host ""
Write-Host "Task ni boshlanish uchun:" -ForegroundColor Cyan
Write-Host "Start-ScheduledTask -TaskName '$taskName'" -ForegroundColor White
Write-Host ""
Write-Host "Task ni to'xtatish uchun:" -ForegroundColor Cyan
Write-Host "Stop-ScheduledTask -TaskName '$taskName'" -ForegroundColor White
Write-Host ""
Write-Host "Task ni boshlanish uchun (GUI):" -ForegroundColor Cyan
Write-Host "taskschd.msc" -ForegroundColor White
Write-Host ""
