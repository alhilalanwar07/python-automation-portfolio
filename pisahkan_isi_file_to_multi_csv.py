import pandas as pd

# Load the CSV file
file_path = 'C:/Users/BPSDA Kolaka/Downloads/wilayah.csv'  # Ganti dengan path dari file wilayah.csv milikmu
wilayah_df = pd.read_csv(file_path, sep=';')

# Memisahkan Provinsi, Kabupaten, Kecamatan, dan Kelurahan
# Memisahkan Provinsi, Kabupaten, Kecamatan, dan Kelurahan berdasarkan jumlah titik dalam kode
wilayah_df['provinsi'] = wilayah_df[wilayah_df['kode'].str.count('\.') == 0]['kode']
wilayah_df['kabupaten'] = wilayah_df[wilayah_df['kode'].str.count('\.') == 1]['kode']
wilayah_df['kecamatan'] = wilayah_df[wilayah_df['kode'].str.count('\.') == 2]['kode']
wilayah_df['kelurahan'] = wilayah_df[wilayah_df['kode'].str.count('\.') == 3]['kode']

# Filter Provinsi (kode wilayah hanya 2 digit pertama)
provinsi_df = wilayah_df[wilayah_df['kode'].str.count('\.') == 0][['kode', 'nama']].drop_duplicates(subset=['kode'])

# Filter Kabupaten (kode wilayah 5 digit pertama)
kabupaten_df = wilayah_df[wilayah_df['kode'].str.count('\.') == 1][['kode', 'nama']].drop_duplicates(subset=['kode'])

# Filter Kecamatan (kode wilayah 8 digit pertama)
kecamatan_df = wilayah_df[wilayah_df['kode'].str.count('\.') == 2][['kode', 'nama']].drop_duplicates(subset=['kode'])

# Filter Kelurahan (kode wilayah lengkap)
kelurahan_df = wilayah_df[wilayah_df['kode'].str.count('\.') == 3][['kode', 'nama']].drop_duplicates(subset=['kode'])

# Simpan ke file CSV terpisah
provinsi_df.to_csv('C:/Users/BPSDA Kolaka/Downloads/provinsi.csv', index=False)
kabupaten_df.to_csv('C:/Users/BPSDA Kolaka/Downloads/kabupaten.csv', index=False)
kecamatan_df.to_csv('C:/Users/BPSDA Kolaka/Downloads/kecamatan.csv', index=False)
kelurahan_df.to_csv('C:/Users/BPSDA Kolaka/Downloads/kelurahan.csv', index=False)

print("Data berhasil dipisahkan dan disimpan ke file CSV masing-masing.")