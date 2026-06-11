# Python Automation & Scripts Portfolio

Repositori ini berisi kumpulan skrip Python yang saya kembangkan untuk otomatisasi tugas, analisis data keuangan, pemrosesan media (video & PDF), serta utilitas database.

## Daftar Project & Skrip

### 1. WhatsApp Automation (`wa_to_siswa.py`)
Mengirim pesan WhatsApp otomatis ke daftar kontak yang dibaca dari file Excel.
* **Fitur:** Mengintegrasikan WhatsApp Desktop URI scheme dengan simulasi input keyboard (`pyautogui`).
* **Kebutuhan File:** Berkas `data_kontak.xlsx` berisi kolom `Nomor` (format kode negara tanpa tanda `+`) dan `Pesan`.
* **Cara Menjalankan:**
  ```bash
  .venv\Scripts\python.exe wa_to_siswa.py
  ```

### 2. Analisis & Screener Saham (`analis_saham.py`, `analisa_kimi.py`)
Modul analisis pasar modal Indonesia (IDX) dan global.
* **`analis_saham.py`**: Mengambil data historis dari Yahoo Finance, menghitung indikator teknikal (RSI, MACD, Ichimoku, SuperTrend, OBV), menganalisis sentimen berita (NLP), dan memprediksi arah tren menggunakan Random Forest Classifier. Visualisasi interaktif diekspor ke format HTML.
* **`analisa_kimi.py`**: Screener saham IDX menggabungkan kondisi teknikal (RSI oversold + lower Bollinger Band) dan analisis volume breakout (Bandarmologi).

### 3. Pemrosesan Video & Otomatisasi Media (`simple_copyright_avoider.py`, `video_segmenter.py`, `zom_vid_optimized.py`)
Skrip manipulasi video menggunakan library `moviepy`.
* **`simple_copyright_avoider.py` & `zom_vid_optimized.py`**: Menerapkan transformasi video (cermin, penyesuaian kecepatan, zoom dinamis, noise, pergeseran warna) untuk memodifikasi metadata visual video asli.
* **`video_segmenter.py`**: Memotong video berdurasi panjang menjadi segmen-segmen pendek (misal: 60 detik) secara otomatis untuk kebutuhan konten vertikal (Shorts/Reels).

### 4. Perencanaan Konten YouTube (`youtube_empire_builder.py`, `youtube_money_machine.py`, `youtube_scaling_secrets.py`)
Skrip simulasi untuk otomatisasi riset ide konten, optimasi metadata SEO YouTube, pemetaan kalender konten 30 hari, kalkulator proyeksi pendapatan, dan struktur otomatisasi tim.

### 5. Utilitas Dokumen & Database
* **`edit_pdf.py`**: Mengubah atau menyensor teks tertentu pada file PDF menggunakan PyMuPDF (`fitz`) dengan mendeteksi koordinat teks dan menimpanya secara presisi.
* **`ekstrak_excel.py`**: Melakukan analisis statistik cepat dan ekspor data dari file anggaran Excel.
* **`excel_to_db.py`**: Membaca file CSV menggunakan `pandas` dan menyimpannya ke MySQL database lewat SQLAlchemy engine.
* **`pisahkan_isi_file_to_multi_csv.py`**: Memisahkan satu dataset kode wilayah administratif Indonesia yang besar menjadi 4 tabel CSV terpisah (Provinsi, Kabupaten, Kecamatan, Kelurahan) berdasarkan pola kedalaman titik pada kode wilayah.

## Instalasi

1. Clone repositori ini:
   ```bash
   git clone https://github.com/alhilalanwar07/python-automation-portfolio.git
   cd python-automation-portfolio
   ```

2. Buat dan aktifkan virtual environment:
   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\activate
   
   # Linux/macOS
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install semua dependensi yang diperlukan:
   ```bash
   pip install -r requirements.txt
   ```

*Catatan: Berkas data lokal (`*.xlsx`, `*.csv`), folder hasil pemrosesan video, file PDF keluaran, dan folder virtual environment diabaikan secara otomatis menggunakan `.gitignore` untuk menjaga keamanan dan ukuran repositori.*
