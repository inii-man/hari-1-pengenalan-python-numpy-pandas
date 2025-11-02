"""
Modul 3: Latihan Operators
==========================

Kerjakan latihan-latihan berikut untuk menguji pemahaman Anda tentang operators.
"""

print("=== LATIHAN OPERATORS ===\n")

# LATIHAN 1: Arithmetic Operators
print("=== LATIHAN 1: ARITHMETIC OPERATORS ===")
"""
Diberikan dua angka: a = 25, b = 7
Hitung dan tampilkan:
1. Hasil penjumlahan
2. Hasil pengurangan  
3. Hasil perkalian
4. Hasil pembagian (float)
5. Hasil pembagian bulat (floor division)
6. Sisa bagi (modulus)
7. Pangkat (a pangkat b)
"""

a = 25
b = 7

print(f"a = {a}, b = {b}")
# Tulis kode Anda di sini:




# LATIHAN 2: Comparison Operators
print("\n\n=== LATIHAN 2: COMPARISON OPERATORS ===")
"""
Buat perbandingan untuk menentukan:
1. Apakah 15 sama dengan 15.0?
2. Apakah 10 tidak sama dengan "10"?
3. Apakah 25 lebih besar dari 20?
4. Apakah 30 lebih kecil atau sama dengan 30?
5. Apakah 8 berada di antara 5 dan 10? (gunakan chaining)
"""

# Tulis kode Anda di sini:




# LATIHAN 3: Logical Operators
print("\n\n=== LATIHAN 3: LOGICAL OPERATORS ===")
"""
Scenario: Sistem penerimaan mahasiswa
- Syarat diterima: umur >= 17 DAN nilai >= 80
- Dapat beasiswa: nilai >= 90 ATAU dari keluarga kurang mampu
- Tidak diterima: TIDAK memenuhi syarat dasar

Test dengan data:
- Calon 1: umur=18, nilai=85, kurang_mampu=False
- Calon 2: umur=16, nilai=95, kurang_mampu=True  
- Calon 3: umur=19, nilai=75, kurang_mampu=True
"""

# Data calon mahasiswa
calon1 = {"umur": 18, "nilai": 85, "kurang_mampu": False}
calon2 = {"umur": 16, "nilai": 95, "kurang_mampu": True}
calon3 = {"umur": 19, "nilai": 75, "kurang_mampu": True}

print("Evaluasi penerimaan mahasiswa:")
# Tulis kode untuk setiap calon di sini:




# LATIHAN 4: Assignment Operators
print("\n\n=== LATIHAN 4: ASSIGNMENT OPERATORS ===")
"""
Mulai dengan x = 100, lakukan operasi berikut secara berurutan
dan tampilkan nilai x setelah setiap operasi:
1. Tambah 50
2. Kurang 25
3. Kali 2
4. Bagi 5
5. Floor division dengan 3
6. Modulus dengan 7
7. Pangkat 2
"""

x = 100
print(f"Nilai awal: x = {x}")

# Tulis kode Anda di sini:




# LATIHAN 5: Operator Precedence
print("\n\n=== LATIHAN 5: OPERATOR PRECEDENCE ===")
"""
Hitung hasil dari ekspresi berikut tanpa menggunakan kalkulator,
lalu verifikasi dengan Python:

1. 2 + 3 * 4
2. (2 + 3) * 4
3. 10 - 6 / 2
4. (10 - 6) / 2
5. 2 ** 3 * 4
6. 2 ** (3 * 4)
7. 15 % 4 + 2 * 3
8. (15 % 4 + 2) * 3
"""

print("Prediksi vs Hasil Python:")
# Tulis prediksi Anda sebagai komentar, lalu hitung dengan Python




# LATIHAN 6: String Comparison
print("\n\n=== LATIHAN 6: STRING COMPARISON ===")
"""
Bandingkan string berikut dan jelaskan hasilnya:
1. "apple" vs "banana" (alphabetical order)
2. "Python" vs "python" (case sensitivity)
3. "123" vs 123 (string vs number)
4. Cek apakah "an" ada dalam "banana"
5. Cek apakah "Python" tidak ada dalam "Java Programming"
"""

# Tulis kode Anda di sini:




# LATIHAN 7: Real World Scenario - Sistem Grading
print("\n\n=== LATIHAN 7: SISTEM GRADING ===")
"""
Buat sistem grading dengan kondisi:
- A: nilai >= 90 DAN kehadiran >= 80%
- B: nilai >= 80 DAN kehadiran >= 75%  
- C: nilai >= 70 DAN kehadiran >= 70%
- D: nilai >= 60 DAN kehadiran >= 65%
- F: selain itu

Test dengan:
- Siswa 1: nilai=92, kehadiran=85
- Siswa 2: nilai=88, kehadiran=70
- Siswa 3: nilai=75, kehadiran=80
- Siswa 4: nilai=65, kehadiran=60
"""

siswa_data = [
    {"nama": "Alice", "nilai": 92, "kehadiran": 85},
    {"nama": "Bob", "nilai": 88, "kehadiran": 70},
    {"nama": "Charlie", "nilai": 75, "kehadiran": 80},
    {"nama": "Diana", "nilai": 65, "kehadiran": 60}
]

print("Sistem Grading:")
# Tulis kode untuk menentukan grade setiap siswa:




# LATIHAN 8: Boolean Logic Challenge
print("\n\n=== LATIHAN 8: BOOLEAN LOGIC CHALLENGE ===")
"""
Evaluasi ekspresi boolean berikut tanpa menjalankan kode:
1. True and False or True
2. not False and True or False
3. (True or False) and not (True and False)
4. not (not True or False) and True

Lalu verifikasi dengan Python.
"""

print("Boolean Logic Challenge:")
# Tulis prediksi sebagai komentar, lalu verifikasi:




# LATIHAN 9: Membership dan Identity
print("\n\n=== LATIHAN 9: MEMBERSHIP DAN IDENTITY ===")
"""
Test membership dan identity operators:
1. Cek apakah "e" ada dalam "Hello"
2. Cek apakah 5 ada dalam list [1, 2, 3, 4, 5]
3. Cek apakah "Python" tidak ada dalam "Java Programming"
4. Buat dua list dengan nilai sama, cek == dan is
5. Assign list ke variable lain, cek == dan is
"""

# Tulis kode Anda di sini:




# LATIHAN 10: Kalkulator Sederhana
print("\n\n=== LATIHAN 10: KALKULATOR SEDERHANA ===")
"""
Buat kalkulator yang:
1. Menerima dua angka
2. Menerima operator (+, -, *, /, //, %, **)
3. Melakukan operasi sesuai operator
4. Menampilkan hasil
5. Handle pembagian dengan nol

Test dengan:
- 15 + 8
- 20 - 7  
- 6 * 9
- 45 / 5
- 17 // 3
- 17 % 3
- 2 ** 8
- 10 / 0 (error case)
"""

def kalkulator(angka1, operator, angka2):
    # Tulis kode kalkulator di sini:
    pass

# Test cases
test_cases = [
    (15, "+", 8),
    (20, "-", 7),
    (6, "*", 9), 
    (45, "/", 5),
    (17, "//", 3),
    (17, "%", 3),
    (2, "**", 8),
    (10, "/", 0)
]

print("Test Kalkulator:")
# Tulis kode untuk test semua cases:




print("\n" + "="*50)
print("Selesaikan semua latihan, lalu cek solutions.py")
print("="*50)