# Nama: Virnie Zahrani Rusman
# NIM : 22615037

# Data uji B
peserta_awal = ["Eko", "Fani", "Gilang"]
peserta_baru = "Hana"

nama_file = "peserta_praktikum.txt"

teks_awal = "\n".join(peserta_awal) + "\n"

with open(nama_file, "w", encoding="utf-8") as f:
    f.write(teks_awal)

with open(nama_file, "a", encoding="utf-8") as f:
    f.write(peserta_baru + "\n")

with open(nama_file, "r", encoding="utf-8") as f:
    isi_file = f.read()

print("Isi file peserta_praktikum.txt:")
print(isi_file, end="")