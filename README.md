# 🚀 Python Automation, Analytics & Media Tools

Selamat datang di repositori kumpulan skrip dan tools otomatisasi berbasis Python. Repositori ini berisi berbagai modul untuk analisis data keuangan (saham), otomatisasi pengiriman pesan (WhatsApp), otomatisasi konten YouTube/media sosial, pengeditan dokumen (PDF/Excel), pengolahan database, serta tools pengeditan video otomatis (anti-copyright & segmentasi).

---

## 📁 Struktur Proyek & Penjelasan Program

Berikut adalah daftar sub-proyek/skrip yang ada di dalam repositori ini beserta kegunaan dan cara menjalankannya:

### 1. 💬 WhatsApp Automation (`script-wa/`)
* **File Utama:** `script-wa/wa_to_siswa.py`
* **Fungsi:** Mengirim pesan WhatsApp otomatis ke daftar kontak yang dibaca dari file Excel menggunakan skema URL WhatsApp Desktop dan kontrol keyboard otomatis (`pyautogui`).
* **Kebutuhan Berkas:** Memerlukan berkas Excel bernama `data_kontak.xlsx` di dalam folder `script-wa` dengan struktur kolom:
  | Nomor | Pesan |
  | :--- | :--- |
  | `08123456789` | `Halo, ini adalah pesan otomatis...` |
* **Cara Menjalankan:**
  ```bash
  cd script-wa
  ..\.venv\Scripts\python.exe wa_to_siswa.py
  ```

---

### 2. 🕌 Islamic Content Creator
* **File Utama:** `islamic_content_creator.py` & `run_islamic_creator.py`
* **Dokumentasi Detail:** [README_Islamic_Content_Creator.md](README_Islamic_Content_Creator.md)
* **Fungsi:** Membantu pembuatan konsep konten islami untuk YouTube (Sholawat, Doa, Kajian, Ceramah, dll.) secara terstruktur. Menghasilkan ide judul viral, deskripsi teroptimasi SEO, ide thumbnail, jadwal upload harian, tag pencarian, dan menyimpannya ke folder `islamic_content_output/` dalam format JSON.
* **Cara Menjalankan:**
  ```bash
  python run_islamic_creator.py
  ```

---

### 3. 📈 Stock Market Analyzers (Analisis & Screener Saham)
* **File:** `analis_saham.py` & `analisa_kimi.py`
* **Fungsi:**
  * `analis_saham.py`: Mengunduh data saham historis (via `yfinance`), menghitung indikator teknikal tingkat lanjut (ATR, VIX, RSI, MACD, Ichimoku Cloud, SuperTrend, VWAP, OBV), memprediksi arah tren menggunakan Machine Learning (Random Forest), menganalisis sentimen berita (NLP), membuat visualisasi interaktif (Plotly), serta mengekspor laporan teks dan HTML interaktif.
  * `analisa_kimi.py`: Melakukan screening saham IDX (Bursa Efek Indonesia) menggunakan perpaduan indikator teknikal (RSI oversold & batas bawah Bollinger Bands) dan analisis Bandarmologi (breakout volume 3x dari rata-rata 20 hari). Hasil screening diekspor ke file CSV.
* **Cara Menjalankan:**
  ```bash
  python analis_saham.py
  python analisa_kimi.py
  ```

---

### 4. 📹 Video Editors & Copyright Avoiders (Pengolahan Video)
* **File:** `simple_copyright_avoider.py`, `video_segmenter.py`, `zom_vid.py`, & `zom_vid_optimized.py`
* **Fungsi:**
  * `simple_copyright_avoider.py`: Menerapkan 6 teknik pengeditan video (horizontal flip, perubahan kecepatan, crop 2%, penambahan watermark transparan, penyesuaian kecerahan/kontras) untuk meminimalkan deteksi otomatis hak cipta.
  * `video_segmenter.py`: Membagi video berdurasi panjang (input default `vid.mkv`) menjadi klip/segmen berdurasi 60 detik secara berurutan dengan jeda interval 2 detik (sangat cocok untuk membuat klip Shorts/Reels).
  * `zom_vid_optimized.py`: Melakukan pemrosesan video lanjutan dengan zoom dinamis siklis, modifikasi kecepatan, rotasi warna, penambahan noise halus, dan pencerminan segmen acak untuk membuat video bebas hak cipta secara otomatis.
* **Cara Menjalankan:**
  ```bash
  python simple_copyright_avoider.py
  python video_segmenter.py
  python zom_vid_optimized.py
  ```

---

### 5. 🤖 YouTube Empire & Scaling Simulators
* **File:** `youtube_empire_builder.py`, `youtube_money_machine.py`, & `youtube_scaling_secrets.py`
* **Fungsi:** Program simulasi strategis berbasis class untuk merancang taktik pertumbuhan channel YouTube secara masif. Fitur meliputi pembuat rencana konten 30 hari otomatis, kalkulator estimasi pendapatan multi-niche, analisis psikologi warna dan ekspresi wajah thumbnail, roadmap pembentukan tim (editor, desainer), strategi global, hingga exit strategy.
* **Cara Menjalankan:**
  ```bash
  python youtube_empire_builder.py
  python youtube_money_machine.py
  python youtube_scaling_secrets.py
  ```

---

### 6. 📄 PDF & Excel Utility Tools
* **File:** `edit_pdf.py` & `ekstrak_excel.py`
* **Fungsi:**
  * `edit_pdf.py`: Menggunakan pustaka PyMuPDF (`fitz`) untuk memodifikasi teks tertentu pada file PDF (misalnya mencari teks harga `"IDR 3,553,804.80"`, menyensornya dengan kotak putih, lalu menuliskan teks baru di koordinat yang sama).
  * `ekstrak_excel.py`: Membaca struktur berkas Excel (default target `Tamplate 2023.xlsx`), menganalisis tipe data setiap kolom pada tiap sheet, menghitung statistik data numerik, dan mengekspor pratinjau data pertama ke file CSV.
* **Cara Menjalankan:**
  ```bash
  python edit_pdf.py
  python ekstrak_excel.py
  ```

---

### 7. 🗄️ Database & CSV Helpers
* **File:** `excel_to_db.py` & `pisahkan_isi_file_to_multi_csv.py`
* **Fungsi:**
  * `excel_to_db.py`: Mengunggah data dari file CSV langsung ke tabel database MySQL lokal menggunakan SQLAlchemy engine.
  * `pisahkan_isi_file_to_multi_csv.py`: Memisahkan file data wilayah administratif Indonesia (`wilayah.csv`) menjadi 4 file CSV terpisah (provinsi, kabupaten, kecamatan, kelurahan) berdasarkan format jumlah tanda titik (`.`) pada kode wilayahnya.
* **Cara Menjalankan:**
  ```bash
  python excel_to_db.py
  python pisahkan_isi_file_to_multi_csv.py
  ```

---

## ⚙️ Persyaratan Sistem & Instalasi

Untuk menjalankan semua skrip yang ada di repositori ini, pastikan Anda telah menginstal Python (disarankan versi 3.10 ke atas) dan semua pustaka dependensi yang dibutuhkan.

### Langkah-langkah Persiapan:

1. **Clone Repositori ini:**
   ```bash
   git clone <URL-REPOSITORY-ANDA>
   cd <NAMA-FOLDER-REPOSITORY>
   ```

2. **Buat dan Aktifkan Virtual Environment:**
   * **Windows:**
     ```powershell
     python -m venv .venv
     .venv\Scripts\activate
     ```
   * **Linux/macOS:**
     ```bash
     python -m venv .venv
     source .venv/bin/activate
     ```

3. **Install Seluruh Dependensi:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚫 File yang Tidak Ikut Diunggah (.gitignore)
Untuk menjaga kebersihan repositori dan keamanan data pribadi Anda, repositori ini telah dikonfigurasi untuk mengecualikan berkas-berkas berikut agar tidak terunggah ke GitHub:
* Folder Virtual Environment (`.venv`, `venv_new/`, `env/`)
* Cache Python (`__pycache__/`, `*.pyc`)
* Berkas Media Besar (`*.mp4`, `*.mkv`, `*.avi`, `*.webm`, `*.mov`, `video_segments/`)
* Berkas Data Pribadi (`*.xlsx`, `*.csv` hasil ekspor data)
* Berkas PDF dan Laporan Hasil Eksekusi Program (seperti file `.html` atau `.txt` analisis saham)
* Konsep hasil output otomatis (`islamic_content_output/`, `youtube_empire_results.json`)

---

## ⚖️ Penafian (Disclaimer)
Skrip di repositori ini ditujukan untuk tujuan pembelajaran, otomatisasi personal, dan analisis data mandiri. Penyalahgunaan skrip otomatisasi (seperti pengiriman spam WhatsApp atau pengunggahan video berhak cipta) sepenuhnya merupakan tanggung jawab pengguna masing-masing.
