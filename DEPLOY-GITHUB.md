# 🚀 Panduan Deploy ke GitHub Pages + Sinkronisasi GitHub Gist

Aplikasi **EPT Master 3000** sudah 100% siap di-deploy ke **GitHub Pages** (gratis selamanya, mendukung PWA untuk di-install di layar utama HP) dan sudah dilengkapi **GitHub Gist Cloud Sync** otomatis antar-device!

---

## Bagian 1: Upload ke GitHub Pages (3 Menit)

1. Buat repository baru di **https://github.com/new**:
   - **Repository name:** `ept-master` (boleh Public agar GitHub Pages gratis aktif)
   - Jangan centang *Add a README* → klik **Create repository**.
2. Buka PowerShell di folder `d:\CPNS 2026\EPT-Prep-App` lalu jalankan:
   ```powershell
   cd "d:\CPNS 2026\EPT-Prep-App"
   git init
   git add .
   git commit -m "Deploy EPT Master 3000 with Neural HD Audio & Gist Sync"
   git branch -M main
   git remote add origin https://github.com/USERNAME_KAMU/ept-master.git
   git push -u origin main
   ```
   *(File `.gitignore` sudah otomatis mengecualikan folder besar `scripts/_piper/`, sehingga total upload hanya ~81 MB!)*
3. Aktifkan **GitHub Pages**:
   - Di halaman repository GitHub-mu, klik **Settings** → **Pages** (menu kiri).
   - Di bagian **Build and deployment** → **Branch**, pilih `main` dan folder `/ (root)` → klik **Save**.
   - Tunggu 1–2 menit → link aplikasimu aktif di:
     `https://USERNAME_KAMU.github.io/ept-master/`
4. **Install di HP (Seperti Aplikasi Native):**
   - Buka link tersebut di Chrome (Android) atau Safari (iPhone) → pilih **"Tambahkan ke Layar Utama / Add to Home Screen"**.

---

## Bagian 2: Aktifkan Sinkronisasi Riwayat Otomatis (GitHub Gist Sync)

1. Buat **GitHub Personal Access Token** (hanya butuh 1 izin):
   - Buka **https://github.com/settings/tokens/new** (Classic Token).
   - **Note:** `EPT Master Sync`
   - **Expiration:** pilih `No expiration` (atau 90 hari).
   - Centang **HANYA kotak `gist`** (tidak perlu centang yang lain!).
   - Klik **Generate token** → salin token (`ghp_...`) dan simpan di tempat aman.
2. **Di Laptop (Device Pertama):**
   - Klik tombol **`☁️ Cloud Sync`** di sidebar kiri bawah.
   - Tempel token `ghp_...` → biarkan kolom *Gist ID* kosong → klik **🔄 Hubungkan & Sinkron Sekarang**.
   - Aplikasi otomatis membuat **Private Secret Gist** (`ept-master-sync.json`) di akun GitHub-mu dan mengunggah seluruh riwayatmu (skor 613, soal salah, bookmark, catatan, flashcard, target!).
3. **Di HP / Tablet (Device Kedua):**
   - Buka link GitHub Pages-mu di HP → klik **`☁️ Cloud Sync`** di pojok kanan atas.
   - Tempel token `ghp_...` yang sama → biarkan *Gist ID* kosong → klik **🔄 Hubungkan & Sinkron Sekarang**.
   - Aplikasi otomatis menemukan Gist pribadimu, menarik semua riwayat dari Laptop, dan selanjutnya **sinkronisasi berjalan otomatis 2 arah** setiap kali kamu belajar!
