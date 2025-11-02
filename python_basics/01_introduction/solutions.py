"""
Modul 1: Solusi Latihan Pengenalan Python
==========================================

Berikut adalah solusi untuk latihan-latihan di exercises.py
"""

# SOLUSI LATIHAN 1: Hello World Kustom
print("=== SOLUSI LATIHAN 1 ===")
print("Halo, nama saya Budi dan hobi saya adalah coding")
# Atau menggunakan variabel:
nama = "Budi"
hobi = "coding"
print("Halo, nama saya", nama, "dan hobi saya adalah", hobi)

# SOLUSI LATIHAN 2: Komentar
print("\n=== SOLUSI LATIHAN 2 ===")
# Ini adalah komentar satu baris

"""
Ini adalah komentar multi-baris
yang bisa mencakup beberapa baris
untuk dokumentasi yang lebih panjang
"""

print("Hello Python")  # Ini komentar di akhir baris

# SOLUSI LATIHAN 3: Calculator Sederhana  
print("\n=== SOLUSI LATIHAN 3 ===")
print("25 + 17 =", 25 + 17)
print("100 - 33 =", 100 - 33)
print("8 * 7 =", 8 * 7)
print("81 / 9 =", 81 / 9)
print("3 pangkat 4 =", 3 ** 4)

# SOLUSI LATIHAN 4: String Manipulation
print("\n=== SOLUSI LATIHAN 4 ===")
# 1. Gabungkan kata
gabungan = "Python" + " " + "Programming"
print("Kata gabungan:", gabungan)

# 2. Ulangi kata
ulang = "Code" * 5
print("Kata berulang:", ulang)

# 3. Hitung panjang
panjang = len("Hello World")
print("Panjang 'Hello World':", panjang)

# SOLUSI LATIHAN 5: Tipe Data
print("\n=== SOLUSI LATIHAN 5 ===")
print("Tipe 100:", type(100))
print("Tipe 3.14159:", type(3.14159))
print("Tipe 'Python':", type("Python"))
print("Tipe True:", type(True))
print("Tipe [1, 2, 3]:", type([1, 2, 3]))

# SOLUSI LATIHAN 6: Conditional Sederhana
print("\n=== SOLUSI LATIHAN 6 ===")
if 15 > 10:
    print("15 lebih besar dari 10")
else:
    print("15 tidak lebih besar dari 10")

# SOLUSI LATIHAN 7: Built-in Functions
print("\n=== SOLUSI LATIHAN 7 ===")
print("Nilai absolut -25:", abs(-25))
print("Nilai maksimum:", max(45, 23, 67, 12, 89))
print("Nilai minimum:", min(45, 23, 67, 12, 89))
print("Panjang 'Python Programming':", len("Python Programming"))

# SOLUSI LATIHAN 8: Kreativitas
print("\n=== SOLUSI LATIHAN 8 ===")
nama = "Sarah"
umur = 22
kota = "Jakarta"
alasan = "ingin menjadi data scientist"

print("Perkenalan:")
print("Nama saya " + nama)
print("Umur saya", umur, "tahun")
print("Saya berasal dari", kota)
print("Saya belajar Python karena", alasan)

# Versi yang lebih kreatif:
print("\n" + "="*30)
print("   BIODATA PROGRAMMER")
print("="*30)
print(f"Nama    : {nama}")
print(f"Umur    : {umur} tahun")
print(f"Kota    : {kota}")
print(f"Motivasi: {alasan}")
print("="*30)

# SOLUSI LATIHAN BONUS: ASCII Art
print("\n=== SOLUSI LATIHAN BONUS ===")

# ASCII Art Hati
print("  ♥♥    ♥♥")
print("♥    ♥♥    ♥")
print("♥           ♥")
print(" ♥         ♥")
print("  ♥       ♥")
print("   ♥     ♥")
print("    ♥   ♥")
print("     ♥ ♥")
print("      ♥")

print("\n--- Alternatif ASCII Art ---")
# Bintang sederhana
print("    *")
print("   ***")
print("  *****")
print(" *******")
print("*********")
print(" *******")
print("  *****")
print("   ***")
print("    *")

print("\n--- Python Logo (sederhana) ---")
print("    ████████")
print("  ██        ██")
print("██  ██    ██  ██")
print("██    ████    ██")
print("██            ██")
print("██    ████    ██")
print("██  ██    ██  ██")
print("  ██        ██")
print("    ████████")

print("\n" + "="*50)
print("🎉 Selamat! Anda telah menyelesaikan Modul 1!")
print("Lanjutkan ke Modul 2 untuk mempelajari Variables.")
print("="*50)