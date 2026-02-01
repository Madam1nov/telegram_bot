@echo off
setlocal enabledelayedexpansion

REM Bot doimiy ishga tushirish scriptasi
REM Xatolik bo'lganda avtomatik qayta boshlaydi

cd /d C:\Users\HP\Desktop\pdf_bot

:start
cls
echo ====================================
echo     PDF Bot - Doimiy Ishga Tushirish
echo ====================================
echo Vaqt: %date% %time%
echo.

REM Virtual environment aktivlashtirish
call venv\Scripts\activate.bat

REM Botni ishga tushirish
python main.py

REM Agar bot to'xtasa, 10 soniyadan keyin qayta boshlaydi
echo.
echo Bot to'xtadi! 10 soniyadan keyin qayta boshlash...
timeout /t 10 /nobreak
goto start
