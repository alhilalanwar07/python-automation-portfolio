import pandas as pd
from sqlalchemy import create_engine

# Konfigurasi koneksi ke database MySQL
db_username = 'root'
db_password = ''
db_host = 'localhost'
db_port = '3306'
db_name = 'kabupaten'

# Buat engine SQLAlchemy untuk koneksi ke MySQL
engine = create_engine(f'mysql+mysqlconnector://{db_username}:{db_password}@{db_host}:{db_port}/{db_name}')

# Baca file CSV
csv_file_path = 'C:/Users/BPSDA Kolaka/Downloads/kabupaten.csv'  # Ganti dengan path file CSV milikmu
df = pd.read_csv(csv_file_path)

# Masukkan data ke tabel MySQL
table_name = 'kabupaten'  # Ganti dengan nama tabel di database MySQL
df.to_sql(name=table_name, con=engine, if_exists='replace', index=False)

print("Data berhasil dimasukkan ke database MySQL.")