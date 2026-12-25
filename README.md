# `thytech-architect`

**ThyTech Universal Architect** adalah package plugin & agent skill lintas framework (**Flutter, React, Next.js, Vue, Laravel, Python, Go, Swift, Kotlin**, dll.) untuk membuat AI bekerja dengan prinsip:

1. **Zero-Assumption & Reuse-First** — AI wajib memindai codebase terlebih dahulu dan memakai 100% helper, warna, ukuran, animasi, komponen, serta kamus i18n yang sudah ada.
2. **Hemat Token (Token-Efficient)** — Menggunakan _1-command codebase scanner_ (`scan_inventory.py`) dan _progressive disclosure_ sehingga tidak boros token untuk pencarian berulang.
3. **Greenfield Ready (Dari 0)** — Jika proyek masih kosong dan belum punya helper/token, AI membangun fondasi inti (`colors`, `sizes`, `motion`, `base widgets`, `l10n`) terlebih dahulu sebelum membuat halaman.
4. **Anti-AI-Slop** — Tidak ada kode terpotong, `TODO` palsu, _dead code_, warna/pixel hardcode, atau tambalan bug sementara.

---

## 📦 Instalasi

### Opsi 1 — Install Global (Sekali Pasang, Berlaku di Semua Proyek)

Cocok untuk pemakaian pribadi di laptop/PC Anda:

```bash
git clone https://github.com/ThyTech/thytech-architect.git
cd thytech-architect
python3 install.py --global
```

> **Catatan Git:** Repositori ini menggunakan format objek `sha256`. Pastikan Git Anda versi `2.42+` (atau gunakan `git --version` untuk mengecek).

_(Di Windows: gunakan `python install.py --global`)_

Atau via shell script (macOS/Linux):

```bash
./install.sh
```

Plugin akan terpasang ke `~/.gemini/config/plugins/thytech-architect/` dan langsung aktif di **semua workspace**.

### Opsi 2 — Install ke Proyek Tertentu (Untuk Tim / Repo Spesifik)

Masuk ke folder proyek Anda lalu jalankan:

```bash
python3 /path/to/thytech-architect/install.py --project .
```

Plugin akan terpasang ke `.agents/plugins/thytech-architect/` di dalam proyek tersebut sehingga bisa ikut di-commit ke Git tim.

### Opsi 3 — Update ke Versi Terbaru

```bash
cd thytech-architect
git pull
python3 install.py --global
```

### Opsi 4 — Cek Status & Uninstall Global

```bash
python3 install.py --status
python3 install.py --uninstall-global
```

---

## 🤖 Aturan Otomatis (Tanpa Perlu Mengetik Slash Command)

Selain slash command, file `rules/AGENTS.md` di dalam package ini otomatis aktif di latar belakang setiap kali Anda berdiskusi dengan AI:

- AI dilarang mengarang warna hex, ukuran pixel, komponen, atau helper baru jika sudah ada di proyek.
- AI otomatis memindai codebase dan mematuhi `AGENTS.md`, `GEMINI.md`, serta `.agents/skills/` proyek lokal tanpa Anda harus mengulang instruksi.
- Satu gaya untuk tema Terang & Gelap: jarak antarkartu memakai satu token global, garis pemisah/tepi memakai satu token hairline yang terlihat di kedua tema, dan setiap perubahan UI dicek di Terang **dan** Gelap.

---

## ⚡ Cara Pakai (Slash Commands)

Cukup ketik `/thytech` di kotak chat AI, maka seluruh perintah otomatis muncul di autocomplete:

| Slash Command            | Fungsi                              | Kapan Dipakai                                                                                                                          |
| :----------------------- | :---------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------- |
| **`/thytech-architect`** | **Menu Interaktif Utama**           | Jika lupa perintah lain—ketik ini saja dan AI akan menampilkan pilihan mode (Buat dari 0, Fitur Baru, Fix Bug, UI Polish, atau Audit). |
| **`/thytech-new-app`**   | **Proyek Baru dari 0 (Greenfield)** | Proyek masih kosong (misal Flutter/Next.js baru). AI siapkan fondasi theme, sizes, motion, base components, & i18n dulu.               |
| **`/thytech-feature`**   | **Tambah Fitur / Halaman Baru**     | Proyek sudah punya helper/komponen. AI scan dulu dan wajib pakai ulang 100% helper, warna, ukuran, animasi, & L10n yang ada.           |
| **`/thytech-fix-bug`**   | **Perbaiki Bug (Root-Cause)**       | Ada error/bug. AI melacak akar masalahnya, memperbaiki semua titik terkait tanpa tambalan sementara, lalu verifikasi analyzer/test.    |
| **`/thytech-ui-polish`** | **Perbaharui / Rapikan Tampilan**   | Kurang puas dengan tampilan UI. AI memperbaiki layout, kontras Light/Dark, & animasi sambil tetap memakai token proyek. Proyek Flutter: playbook responsif di `skills/thytech-ui-polish/references/flutter/`.                |
| **`/thytech-audit`**     | **Audit & Bersihkan AI Slop**       | Mengecek dan membersihkan warna/pixel hardcode, teks belum di-i18n, kode duplikat, dan _dead code_.                                    |

---

## 🧭 Tutorial Penggunaan Lengkap

### 1. Tidak Hafal Perintah? Pakai `/thytech-architect`

Cukup ketik:

```text
/thytech-architect
```

AI akan langsung memunculkan pilihan interaktif:

1. Tambah fitur atau halaman baru (Reuse-First)
2. Buat proyek / aplikasi baru dari 0 (Greenfield)
3. Perbaiki bug / error (Root-Cause Fix)
4. Perbaharui / perbaiki tampilan UI (UI Polish)
5. Audit & bersihkan kode (Anti-AI-Slop)

### 2. Membuat Proyek Baru dari 0 (Misal Flutter / React / Laravel)

```text
/thytech-new-app Buatkan aplikasi catatan keuangan pribadi dengan tema Light/Dark yang rapi.
```

AI akan:

1. Mengecek stack proyek.
2. Membuat fondasi inti terlebih dahulu (`colors`, `sizes`, `motion`, `base widgets/components`, `i18n`).
3. Membangun halaman di atas fondasi tersebut tanpa satu pun nilai hardcode.

### 3. Menambah Halaman / Fitur di Proyek yang Sudah Ada

```text
/thytech-feature Buatkan halaman Riwayat Transaksi sesuai standar dan komponen proyek ini.
```

AI otomatis menjalankan `scan_inventory.py`, membaca `AGENTS.md` / `.agents/skills/` proyek, lalu memakai komponen, warna, ukuran, dan animasi yang sudah ada tanpa membuat asumsi sendiri.

### 4. Memperbaiki Bug

```text
/thytech-fix-bug Tombol simpan terus berputar saat koneksi lambat di halaman profil.
```

AI melacak akar masalahnya, memperbaiki tanpa `catch (_) {}` kosong, dan menjalankan `flutter analyze` / `tsc --noEmit` / test hingga 0 error.

### 5. Memperbaharui Tampilan UI yang Kurang Suka

```text
/thytech-ui-polish Tampilan kartu dashboard terasa terlalu padat dan kontras mode terangnya kurang jelas.
```

AI merapikan tata letak dan kontras menggunakan token desain resmi proyek (tanpa merusak tema atau menulis hex mentah).

### 6. Audit Kode (Anti-AI-Slop)

```text
/thytech-audit Periksa folder lib/features/auth apakah masih ada warna hardcode, duplikasi, atau kode tidak terpakai.
```

---

## 🔍 Bagaimana `scan_inventory.py` Menghemat Token?

Daripada AI membuang ribuan token untuk menjalankan belasan perintah pencarian file, `scan_inventory.py` memindai seluruh proyek dalam **1 perintah (< 0,5 detik)** dan langsung memetakan:

- Stack proyek (Flutter, React/Next/Vue/Tailwind, Laravel, Python, Go, Swift, Kotlin)
- File rules & skills lokal (`AGENTS.md`, `GEMINI.md`, `.agents/skills/`)
- File warna & tema
- File ukuran, spacing, & tipografi
- File animasi, Lottie/Rive, & transisi
- Daftar komponen/widget & helper/utils
- File lokalisasi (i18n / L10n) & skrip audit

Anda juga bisa menjalankannya langsung di terminal untuk melihat peta proyek Anda:

```bash
python3 ~/.gemini/config/plugins/thytech-architect/skills/thytech-architect/scripts/scan_inventory.py /path/ke/proyek
```

---

## 🚀 Push ke GitHub

```bash
cd thytech-architect
git init --object-format=sha256 -b main
git add .
git commit -m "feat: initial release of thytech-architect"
git remote add origin https://github.com/ThyTech/thytech-architect.git
git push -u origin main
```

---

**Dibuat oleh ThyTech** — _Clean code, zero assumptions, token-efficient across every stack._
