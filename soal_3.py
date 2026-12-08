# Nama: Virnie Zahrani Rusman
# NIM : 22615037

# Data uji B
data = [("Dinda", 100, 90), ("EKo", 60, 70), ("Fani", 85, 75)]

total = 0

print(f"{'Nama':<10} {'Tugas':>8} {'Kuis':>8} {'Nilai Akhir':>12}")
print("-" * 41)

for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir
    print(f"{nama:<10} {tugas:>8.2f} {kuis:>8.2f} {akhir:>12.2f}")

rata = total / len(data)
print("-" * 41)
print(f"{'Rata-rata Nilai Akhir Kelas':<28} {rata:>12.2f}")