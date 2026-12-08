# Nama: Virnie Zahrani Rusman
# NIM : 22615037

# Data uji B
antrean = ["Fani", "Gilang", "Hana"]
nama_baru = "Indra"
nama_prioritas = "Joko"

antrean.append(nama_baru)
antrean.insert(0, nama_prioritas)
dilayani = antrean.pop(0)

print(f"Dilayani          : {dilayani}")
print(f"Sisa antrean      : {antrean}")
print(f"Jumlah tersisa    : {len(antrean)}")
print(f"2 nama terdepan   : {antrean[:2]}")