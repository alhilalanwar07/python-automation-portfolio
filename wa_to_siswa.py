import pandas as pd
import pyautogui
import time
import webbrowser
import urllib.parse

# 1. Baca file Excel
# Pastikan nama file dan path sesuai dengan lokasimu
file_excel = 'data_kontak.xlsx'
try:
    df = pd.read_excel(file_excel)
except FileNotFoundError:
    print(f"File {file_excel} tidak ditemukan.")
    exit()

# Jeda awal agar kamu bisa pindah ke layar yang benar jika diperlukan
print("Skrip akan berjalan dalam 3 detik...")
time.sleep(3)

# 2. Looping setiap baris di Excel
for index, row in df.iterrows():
    # Sesuaikan 'Nomor' dan 'Pesan' dengan header di Excel-mu
    nomor = str(row['Nomor']).strip()
    pesan = str(row['Pesan'])

    # Format nomor: pastikan menggunakan kode negara tanpa '+'
    if nomor.startswith('0'):
        nomor = '62' + nomor[1:]

    # Encode pesan agar aman di URL
    pesan_encoded = urllib.parse.quote(pesan)
    
    # Gunakan URI Scheme WhatsApp Desktop
    url = f"whatsapp://send?phone={nomor}&text={pesan_encoded}"
    
    # Buka URL (akan memicu WhatsApp Desktop di Windows)
    webbrowser.open(url)
    
    # Beri waktu WA Desktop untuk loading dan memuat chat
    # SESUAIKAN ANGKA INI dengan kecepatan PC/Internetmu
    time.sleep(5) 
    
    # Tekan enter untuk mengirim pesan
    pyautogui.press('enter')
    
    # Jeda antar pengiriman agar tidak dianggap spam
    time.sleep(3)
    
print("Proses selesai.")