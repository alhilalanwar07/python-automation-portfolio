# Python Automation & Scripts Portfolio

Repositori ini memuat koleksi skrip Python untuk otomatisasi alur kerja, analisis data, pemrosesan media, dan utilitas pengembangan. Skrip dirancang untuk berjalan secara mandiri dan mencakup berbagai studi kasus dari manipulasi dokumen hingga pemodelan machine learning sederhana untuk saham.

## 🛠️ Persiapan Lingkungan (Setup)

Sebelum menjalankan skrip, pastikan Anda telah menyiapkan environment Python dan menginstal seluruh dependensi.

1. **Clone repositori:**
   ```bash
   git clone https://github.com/alhilalanwar07/python-automation-portfolio.git
   cd python-automation-portfolio
   ```

2. **Setup Virtual Environment:**
   ```bash
   python -m venv .venv
   
   # Aktivasi di Windows:
   .venv\Scripts\activate
   # Aktivasi di Linux/macOS:
   source .venv/bin/activate
   ```

3. **Install Dependensi:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 📁 Daftar Skrip & Penggunaan

### 1. Otomatisasi WhatsApp (`wa_to_siswa.py`)
Skrip ini mengotomatiskan pengiriman pesan masal melalui WhatsApp Desktop.
* **Kegunaan:** Sangat berguna untuk mengirimkan pengumuman atau tagihan kepada banyak kontak (misalnya siswa) tanpa memerlukan akses API resmi.
* **Cara Pakai:**
  1. Siapkan file `data_kontak.xlsx` di root direktori proyek.
  2. Pastikan file Excel memiliki dua kolom utama: `Nomor` (gunakan kode negara tanpa `+`, contoh: `62812...` atau `0812...`) dan `Pesan`.
  3. Buka aplikasi WhatsApp Desktop dan pastikan Anda sudah login.
  4. Jalankan perintah:
     ```bash
     python wa_to_siswa.py
     ```
  5. Skrip akan memicu URL scheme `whatsapp://send` dan menggunakan simulasi input `pyautogui` untuk menekan *Enter*. Pastikan tidak menggerakkan mouse selama proses berjalan.

### 2. Analisis & Screener Saham
Kumpulan skrip untuk analisis teknikal dan kuantitatif pasar modal.
* **`analis_saham.py`**
  * **Kegunaan:** Melakukan analisis teknikal komprehensif (RSI, MACD, Ichimoku, SuperTrend, VWAP) dan memprediksi tren menggunakan model Machine Learning (Random Forest Classifier).
  * **Cara Pakai:** Jalankan `python analis_saham.py`. Skrip akan mengunduh data via `yfinance` untuk ticker yang dikonfigurasi, melakukan analisis, dan menghasilkan laporan berformat HTML (grafik Plotly interaktif) serta laporan teks (.txt).
* **`analisa_kimi.py`**
  * **Kegunaan:** Screener saham Bursa Efek Indonesia (IDX) yang mendeteksi sinyal beli berdasarkan *RSI Oversold*, persilangan *Bollinger Band*, dan lonjakan volume breakout (analisis Bandarmologi).
  * **Cara Pakai:** Jalankan `python analisa_kimi.py`. Hasil saham yang lolos kriteria beserta metrik *win rate* historis (menggunakan backtesting `vectorbt`) akan langsung disimpan ke file CSV.

### 3. Pemrosesan Video & Manipulasi Hak Cipta
Skrip pengolahan video otomatis menggunakan pustaka `moviepy`.
* **`video_segmenter.py`**
  * **Kegunaan:** Memotong video panjang menjadi beberapa segmen pendek secara otomatis. Sangat efisien untuk produksi konten vertikal (YouTube Shorts, Reels, atau TikTok).
  * **Cara Pakai:** Sesuaikan variabel nama file input di dalam skrip (default mencari `vid.mkv`), atur durasi potongan (misal 60 detik). Jalankan `python video_segmenter.py`. Hasil pemotongan akan digenerate ke folder `video_segments/`.
* **`zom_vid_optimized.py` & `simple_copyright_avoider.py`**
  * **Kegunaan:** Memodifikasi identitas visual dan audio dari sebuah video (seperti crop, flip, penambahan noise halus, *color shifting*, dan modulasi kecepatan dinamis) dengan tujuan mengaburkan deteksi algoritma *Content ID*.
  * **Cara Pakai:** Tentukan nama video target di dalam source code, lalu eksekusi skrip. Skrip akan memproses iterasi frame-by-frame secara paralel dan merender video baru yang sudah dienkode ulang.

### 4. Perencanaan Konten YouTube & Simulasi Strategi
Skrip konseptual untuk merencanakan master-plan strategi channel YouTube.
* **`youtube_empire_builder.py`, `youtube_money_machine.py`, `youtube_scaling_secrets.py`**
  * **Kegunaan:** Menghasilkan ribuan ide konten viral, mengestimasi proyeksi pendapatan berdasarkan jenis niche (CPM analysis), merancang struktur kalender konten bulanan, hingga memetakan strategi *scaling* dan kebutuhan tim.
  * **Cara Pakai:** Eksekusi skrip pilihan Anda (contoh: `python youtube_money_machine.py`). Sistem akan menyimulasikan strategi, memformulasikan *hook*, panduan CTR thumbnail, lalu mencetak ringkasan ke konsol dan menyimpannya dalam format `.json`.

### 5. Utilitas Dokumen, Excel, dan Database
* **`edit_pdf.py`**
  * **Kegunaan:** Secara terprogram menimpa (menyensor) teks lama pada file PDF dan menggantinya dengan teks baru pada koordinat layout yang tepat menggunakan library PyMuPDF.
  * **Cara Pakai:** Pastikan `H_18639993.pdf` tersedia, jalankan skrip, dan `invoice_baru.pdf` dengan nilai nominal yang sudah direvisi akan dihasilkan.
* **`ekstrak_excel.py`**
  * **Kegunaan:** Melakukan *data profiling* otomatis dari file Excel (membaca tipe kolom, shape, statistik numerik dasar) dan mengekspor pratinjau cuplikan data ke CSV.
  * **Cara Pakai:** Sesuaikan path file target di baris bawah skrip (`if __name__ == "__main__":`), lalu jalankan.
* **`excel_to_db.py`**
  * **Kegunaan:** Migrasi cepat (ETL sederhana) dari format CSV ke tabel database MySQL menggunakan Pandas dan engine SQLAlchemy.
  * **Cara Pakai:** Pastikan server MySQL berjalan lokal. Sesuaikan kredensial database (username, password, port) di dalam skrip, pastikan path CSV benar, lalu eksekusi.
* **`pisahkan_isi_file_to_multi_csv.py`**
  * **Kegunaan:** Parsing data hierarki (misalnya data wilayah administratif BPS) dari satu file CSV besar, lalu memecahnya menjadi empat file spesifik (Provinsi, Kabupaten, Kecamatan, Kelurahan) berdasarkan deteksi pola titik.
  * **Cara Pakai:** Sesuaikan path direktori input dan output di source code, kemudian jalankan.

---

## 🔒 Catatan Keamanan & Kontribusi
- **Private Data Integrity:** File yang berpotensi mengandung data sensitif (seperti `data_kontak.xlsx`, dan credential environment) maupun file *output* komputasi besar (video `.mp4/.mkv`, PDF hasil render, JSON report) telah secara eksplisit diabaikan konfigurasinya dalam `.gitignore`. Saat melakukan clone, Anda perlu menduplikasi file lokal (seperti `data_kontak.xlsx`) secara manual sesuai skema tabel yang tertulis.
- **Batasan Penggunaan (Disclaimer):** Alat manipulasi video anti-hak-cipta dan bot otomatisasi WhatsApp disediakan semata-mata untuk eksperimen rekayasa perangkat lunak dan edukasi algoritma. Segala bentuk pelanggaran *Term of Service* platform tujuan berada di luar tanggung jawab *repository maintainer*.
