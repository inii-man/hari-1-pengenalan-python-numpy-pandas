"""
Modul 2: Latihan Variables dan Data Types
==========================================

Kerjakan latihan-latihan berikut untuk menguji pemahaman Anda tentang
variables dan tipe data dalam Python.
"""

print("=== LATIHAN VARIABLES DAN DATA TYPES ===\n")

# LATIHAN 1: Deklarasi Variable
print("=== LATIHAN 1: DEKLARASI VARIABLE ===")
"""
Buatlah variable untuk menyimpan informasi berikut:
- Nama Anda
- Umur Anda  
- Tinggi badan (dalam cm)
- Apakah Anda seorang mahasiswa (True/False)
- Hobby favorit Anda

Lalu tampilkan semua informasi tersebut dengan format yang rapi.
"""

# Tulis kode Anda di sini:




# LATIHAN 2: String Manipulation
print("\n=== LATIHAN 2: STRING MANIPULATION ===")
"""
Diberikan nama depan dan nama belakang terpisah.
Tugas:
1. Gabungkan menjadi nama lengkap
2. Ubah ke huruf besar semua
3. Ubah ke huruf kecil semua
4. Ubah ke title case (huruf pertama besar)
5. Hitung jumlah karakter dalam nama lengkap
"""

nama_depan = "john"
nama_belakang = "doe"

# Tulis kode Anda di sini:




# LATIHAN 3: Operasi Numeric
print("\n=== LATIHAN 3: OPERASI NUMERIC ===")
"""
Buatlah kalkulator sederhana yang:
1. Menghitung luas persegi panjang (panjang × lebar)
2. Menghitung luas lingkaran (π × r²)
3. Konversi suhu Celsius ke Fahrenheit (F = C × 9/5 + 32)
4. Menghitung rata-rata dari 5 nilai ujian
"""

# Data untuk perhitungan
panjang = 10
lebar = 5
radius = 7
PI = 3.14159
celsius = 25
nilai1, nilai2, nilai3, nilai4, nilai5 = 85, 90, 78, 92, 88

# Tulis kode Anda di sini:




# LATIHAN 4: Type Conversion
print("\n=== LATIHAN 4: TYPE CONVERSION ===")
"""
Lakukan konversi tipe data berikut:
1. String "123" menjadi integer
2. String "45.67" menjadi float
3. Integer 789 menjadi string
4. Float 12.34 menjadi integer
5. String "True" menjadi boolean (gunakan eval atau manual)
"""

string_int = "123"
string_float = "45.67"
int_value = 789
float_value = 12.34
string_bool = "True"

# Tulis kode Anda di sini:




# LATIHAN 5: Boolean Logic
print("\n=== LATIHAN 5: BOOLEAN LOGIC ===")
"""
Buat program yang menentukan:
1. Apakah seseorang bisa menonton film R-rated (umur >= 17)
2. Apakah seseorang bisa mendapat diskon senior (umur >= 60)
3. Apakah seseorang dalam kategori usia produktif (18 <= umur <= 64)
4. Apakah nilai ujian termasuk lulus (>= 70)
"""

umur_person = 25
nilai_ujian = 85

# Tulis kode Anda di sini:




# LATIHAN 6: Multiple Assignment dan Swapping
print("\n=== LATIHAN 6: MULTIPLE ASSIGNMENT ===")
"""
1. Assign nilai 100, 200, 300 ke variable a, b, c sekaligus
2. Assign nilai yang sama (50) ke variable x, y, z sekaligus  
3. Tukar nilai variable p dan q tanpa menggunakan variable tambahan
"""

# Tulis kode Anda di sini:
p = 10
q = 20
print(f"Sebelum swap: p={p}, q={q}")

# Kode swap di sini

print(f"Setelah swap: p={p}, q={q}")


# LATIHAN 7: Input dari User
print("\n=== LATIHAN 7: INPUT DARI USER ===")
"""
Buat program yang meminta input dari user:
1. Nama
2. Umur (konversi ke integer)
3. Tinggi badan (konversi ke float)
4. Apakah mahasiswa (input y/n, konversi ke boolean)

Lalu tampilkan ringkasan informasi user.
Uncomment kode di bawah untuk testing:
"""

# nama_user = input("Masukkan nama: ")
# umur_user = int(input("Masukkan umur: "))
# tinggi_user = float(input("Masukkan tinggi (cm): "))
# mahasiswa_input = input("Apakah Anda mahasiswa? (y/n): ")
# is_mahasiswa = mahasiswa_input.lower() == 'y'

# print(f"\n=== RINGKASAN USER ===")
# print(f"Nama: {nama_user}")
# print(f"Umur: {umur_user} tahun")
# print(f"Tinggi: {tinggi_user} cm")
# print(f"Status: {'Mahasiswa' if is_mahasiswa else 'Bukan Mahasiswa'}")


# LATIHAN 8: Aplikasi Praktis - Sistem Penilaian
print("\n=== LATIHAN 8: SISTEM PENILAIAN ===")
"""
Buat sistem penilaian dengan ketentuan:
- Input: nilai 0-100
- Grade: A (90-100), B (80-89), C (70-79), D (60-69), F (<60)
- Status: Lulus (>=70), Tidak Lulus (<70)

Implementasikan untuk beberapa nilai dan tampilkan hasilnya.
"""

nilai_siswa1 = 95
nilai_siswa2 = 78
nilai_siswa3 = 65

# Tulis kode Anda di sini:




# LATIHAN 9: Format String Advanced
print("\n=== LATIHAN 9: FORMAT STRING ===")
"""
Tampilkan informasi produk dengan format yang rapi:
- Nama produk
- Harga (dengan format currency)
- Diskon dalam persen
- Harga setelah diskon
- Status (mahal jika > 1 juta, murah jika <= 1 juta)

Gunakan berbagai metode format string (f-string, .format(), %)
"""

nama_produk = "Smartphone"
harga_asli = 1500000
diskon_persen = 15

# Tulis kode Anda di sini:




# LATIHAN 10: Variable Scope dan Naming
print("\n=== LATIHAN 10: VARIABLE NAMING ===")
"""
Perbaiki nama-nama variable berikut agar sesuai dengan Python convention:
- 2nama -> ?
- class -> ?
- my-age -> ?
- FIRSTNAME -> ?
- temp_Value -> ?

Buat variable baru dengan nama yang benar dan assign nilai yang sesuai.
"""

# Variable yang perlu diperbaiki (tulis versi yang benar):
# 2nama = "John"  # Error!
# class = "A"     # Error!
# my-age = 25     # Error!

# Tulis variable dengan nama yang benar di sini:




print("\n" + "="*50)
print("Selesaikan semua latihan, lalu cek solutions.py")
print("="*50)