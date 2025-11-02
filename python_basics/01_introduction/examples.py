"""
Modul 1: Contoh-contoh Kode Pengenalan Python
===================================================

File ini berisi contoh-contoh kode untuk memahami dasar-dasar Python.
Jalankan file ini dengan: python examples.py
"""

# 1. Hello World - Program Python pertama
print("=== 1. HELLO WORLD ===")
print("Hello, World!")
print("Selamat datang di Python!")

# 2. Komentar dalam Python
print("\n=== 2. KOMENTAR ===")
# Ini adalah komentar satu baris
print("Komentar tidak akan dijalankan")

"""
Ini adalah komentar multi-baris
Bisa digunakan untuk dokumentasi
yang lebih panjang
"""

# 3. Python sebagai Calculator
print("\n=== 3. PYTHON SEBAGAI CALCULATOR ===")
print("2 + 3 =", 2 + 3)
print("10 - 5 =", 10 - 5)
print("4 * 6 =", 4 * 6)
print("15 / 3 =", 15 / 3)
print("2 ** 3 =", 2 ** 3)  # Pangkat

# 4. Menampilkan tipe data
print("\n=== 4. MENAMPILKAN TIPE DATA ===")
print("Tipe dari 42:", type(42))
print("Tipe dari 3.14:", type(3.14))
print("Tipe dari 'Hello':", type('Hello'))
print("Tipe dari True:", type(True))

# 5. String operations
print("\n=== 5. OPERASI STRING ===")
print("Hello" + " " + "World")
print("Python" * 3)
print("Panjang kata 'Python':", len("Python"))

# 6. Indentasi Python
print("\n=== 6. CONTOH INDENTASI ===")
x = 10
if x > 5:
    print("x lebih besar dari 5")
    print("Ini juga di dalam blok if")
print("Ini di luar blok if")

# 7. Beberapa built-in functions berguna
print("\n=== 7. BUILT-IN FUNCTIONS ===")
print("Nilai absolut dari -5:", abs(-5))
print("Nilai maksimum dari [1,5,3]:", max([1, 5, 3]))
print("Nilai minimum dari [1,5,3]:", min([1, 5, 3]))
print("Panjang list [1,2,3,4,5]:", len([1, 2, 3, 4, 5]))

# 8. Help function
print("\n=== 8. MENGGUNAKAN HELP ===")
print("Gunakan help() untuk mendapatkan bantuan")
print("Contoh: help(print) - akan menampilkan dokumentasi fungsi print")
# help(print)  # Uncomment untuk melihat dokumentasi

# 9. Python Zen
print("\n=== 9. ZEN OF PYTHON ===")
print("Ketik 'import this' di Python shell untuk melihat Zen of Python")

# 10. Interactive mode simulation
print("\n=== 10. SIMULASI INTERACTIVE MODE ===")
print("Di interactive mode, Anda bisa langsung mengetik:")
print(">>> 2 + 2")
print("4")
print(">>> 'Hello' * 3")
print("'HelloHelloHello'")

# Pesan penutup
print("\n" + "="*50)
print("Selamat! Anda telah menjalankan program Python pertama!")
print("Lanjutkan ke modul berikutnya untuk mempelajari variables.")
print("="*50)