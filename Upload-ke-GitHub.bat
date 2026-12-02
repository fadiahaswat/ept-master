@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
title Upload EPT Master 3000 ke GitHub Pages
cd /d "%~dp0"

echo ========================================================
echo   UPLOAD / UPDATE EPT MASTER 3000 KE GITHUB PAGES
echo ========================================================
echo.

set "EXISTING_URL="
for /f "delims=" %%i in ('git remote get-url origin 2^>nul') do set "EXISTING_URL=%%i"

if not "%EXISTING_URL%"=="" (
  echo Repo GitHub terdeteksi otomatis:
  echo   %EXISTING_URL%
  echo.
  goto :DO_PUSH
)

echo Pastikan kamu sudah membuat repository baru di:
echo   https://github.com/new
echo.
set /p "REPO_URL=Tempel link repo GitHub-mu: "
if "%REPO_URL%"=="" (
  echo [!] Link kosong. Dibatalkan.
  pause
  exit /b 1
)
git remote add origin "%REPO_URL%"

:DO_PUSH
echo [1/2] Menyimpan perubahan terbaru...
git add .
git diff --cached --quiet || git commit -m "Update EPT Master 3000"
git branch -M main

echo [2/2] Mengunggah ke GitHub...
echo.
git push -u origin main

if %errorlevel% equ 0 (
  echo.
  echo ========================================================
  echo   BERHASIL TERUNGGAH KE GITHUB!
  echo ========================================================
  echo Tunggu 1-2 menit lalu refresh link GitHub Pages di HP/Laptop.
  echo.
) else (
  echo.
  echo [!] Upload belum berhasil. Pastikan koneksi internet aktif dan sudah login GitHub.
)
pause
