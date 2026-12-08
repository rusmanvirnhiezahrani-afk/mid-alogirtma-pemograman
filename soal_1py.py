# Nama: Virnhie zahrani rusman
# NIM : 22615037

nama_input = " buDI santoso "
nim_input = "024012"
kelas_input = " sti-b "

nama = nama_input.strip().title()
kelas = kelas_input.strip().upper()
nim = str(nim_input).strip()

kode = f"{kelas}-{nim[-3:]}"

print(f"{'Nama':<6}: {nama}")
print(f"{'NIM':<6}: {nim}")
print(f"{'Kelas':<6}: {kelas}")
print(f"{'Kode':<6}: {kode}")