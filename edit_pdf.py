import fitz  # PyMuPDF

# Buka file PDF
doc = fitz.open("H_18639993.pdf")

# Loop setiap halaman
for page in doc:
    text_instances = page.search_for("IDR 3,553,804.80")  # Cari teks lama
    for inst in text_instances:
        # Tutup teks lama
        page.add_redact_annot(inst, fill=(1, 1, 1))  # Tutup dengan warna putih
        page.apply_redactions()

        # Tambahkan teks baru di posisi yang sama
        page.insert_text(
            inst.x0, inst.y0,  # Koordinat kiri atas teks lama
            "IDR 19,868,400.00",
            fontname="helv",   # Gunakan font yang mirip seperti Helvetica
            fontsize=11.5,     # Sesuaikan ukurannya agar terlihat rapi
            color=(0, 0, 0)    # Warna hitam
        )

doc.save("invoice_baru.pdf")
