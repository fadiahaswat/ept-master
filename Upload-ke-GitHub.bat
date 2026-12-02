@echo off
chcp 65001 >nul
title Upload EPT Master 3000 ke GitHub Pages
cd /d "%~dp0"

echo ========================================================
echo   UPLOAD EPT MASTER 3000 KE GITHUB PAGES (OTOMATIS)
echo ========================================================
echo.
echo Pastikan kamu sudah membuat repository baru di:
echo   https://github.com/new  (misal nama: ept-master)
echo.
set /p REPO_URL=Tempel link repo GitHub-mu (contoh: https://github.com/nama/ept-master.git): 

if "%REPO_URL%"=="" (
  echo.
  echo [!] Link kosong. Dibatalkan.
  pause
  exit /b 1
)

echo.
echo [1/3] Menyiapkan file terbaru...
git add .
git diff --cached --quiet || git commit -m "Update EPT Master 3000"
git branch -M main

echo [2/3] Menghubungkan ke repository GitHub...
git remote remove origin 2>nul
git remote add origin "%REPO_URL%"

echo [3/3] Mengunggah ke GitHub (jika muncul jendela Login GitHub, klik Sign in)...
echo.
git push -u origin main

if %errorlevel% equ 0 (
  echo.
  echo ========================================================
  echo   BERHASIL TERUNGGAH KE GITHUB!
  echo ========================================================
  echo Langkah terakhir di browser:
  echo   1. Buka repo GitHub-mu -> Settings -> Pages
  echo   2. Di Branch pilih "main" dan "/ (root)" -> klik Save
  echo   3. Tunggu 1-2 menit, link aplikasimu siap dibuka di HP!
  echo.
) else (
  echo.
  echo [!] Upload belum berhasil. Pastikan link repo benar dan kamu sudah login GitHub.
)
pause
