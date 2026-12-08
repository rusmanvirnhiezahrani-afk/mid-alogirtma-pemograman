# Nama: Virnie Zahrani Rusman
# NIM : 22615037

#Data uji C
produk = ("Paket Sensor", 37500.50)
jumlah = 4

nama_paket, harga = produk
subtotal = harga * jumlah

if subtotal >= 150000:
    diskon = 0.10 * subtotal
else:
    diskon = 0

bayar = subtotal - diskon

lebar_label = 10
lebar_angka = 12

print(f"{'Paket':<{lebar_label}}: {nama_paket}")
print(f"{'Jumlah':<{lebar_label}}: {jumlah:>{lebar_angka}}")
print(f"{'Harga':<{lebar_label}}: {harga:>{lebar_angka}.2f}")
print(f"{'Subtotal':<{lebar_label}}: {subtotal:>{lebar_angka}.2f}")
print(f"{'Diskon':<{lebar_label}}: {diskon:>{lebar_angka}.2f}")
print(f"{'Bayar':<{lebar_label}}: {bayar:>{lebar_angka}.2f}")