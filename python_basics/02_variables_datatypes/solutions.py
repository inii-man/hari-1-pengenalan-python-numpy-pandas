"""
Modul 2: Solusi Latihan Variables dan Data Types
================================================

Berikut adalah solusi untuk latihan-latihan di exercises.py
"""

print("=== SOLUSI LATIHAN VARIABLES DAN DATA TYPES ===\n")

# SOLUSI LATIHAN 1: Deklarasi Variable
print("=== SOLUSI LATIHAN 1: DEKLARASI VARIABLE ===")

# Deklarasi variable
nama_saya = "Sarah"
umur_saya = 22
tinggi_saya = 165.5
is_mahasiswa = True
hobby_favorit = "membaca buku"

# Tampilkan informasi
print("Informasi Personal:")
print(f"Nama: {nama_saya}")
print(f"Umur: {umur_saya} tahun")
print(f"Tinggi: {tinggi_saya} cm")
print(f"Status: {'Mahasiswa' if is_mahasiswa else 'Bukan Mahasiswa'}")
print(f"Hobby: {hobby_favorit}")

# SOLUSI LATIHAN 2: String Manipulation
print("\n=== SOLUSI LATIHAN 2: STRING MANIPULATION ===")

nama_depan = "john"
nama_belakang = "doe"

# 1. Gabungkan nama
nama_lengkap = nama_depan + " " + nama_belakang
print(f"1. Nama lengkap: {nama_lengkap}")

# 2. Huruf besar semua
nama_upper = nama_lengkap.upper()
print(f"2. Huruf besar: {nama_upper}")

# 3. Huruf kecil semua
nama_lower = nama_lengkap.lower()
print(f"3. Huruf kecil: {nama_lower}")

# 4. Title case
nama_title = nama_lengkap.title()
print(f"4. Title case: {nama_title}")

# 5. Hitung karakter
jumlah_karakter = len(nama_lengkap)
print(f"5. Jumlah karakter: {jumlah_karakter}")

# SOLUSI LATIHAN 3: Operasi Numeric
print("\n=== SOLUSI LATIHAN 3: OPERASI NUMERIC ===")

panjang = 10
lebar = 5
radius = 7
PI = 3.14159
celsius = 25
nilai1, nilai2, nilai3, nilai4, nilai5 = 85, 90, 78, 92, 88

# 1. Luas persegi panjang
luas_persegi_panjang = panjang * lebar
print(f"1. Luas persegi panjang: {luas_persegi_panjang} cm²")

# 2. Luas lingkaran
luas_lingkaran = PI * radius ** 2
print(f"2. Luas lingkaran: {luas_lingkaran:.2f} cm²")

# 3. Konversi Celsius ke Fahrenheit
fahrenheit = celsius * 9/5 + 32
print(f"3. {celsius}°C = {fahrenheit}°F")

# 4. Rata-rata nilai
rata_rata = (nilai1 + nilai2 + nilai3 + nilai4 + nilai5) / 5
print(f"4. Rata-rata nilai: {rata_rata}")

# SOLUSI LATIHAN 4: Type Conversion
print("\n=== SOLUSI LATIHAN 4: TYPE CONVERSION ===")

string_int = "123"
string_float = "45.67"
int_value = 789
float_value = 12.34
string_bool = "True"

# 1. String ke integer
converted_int = int(string_int)
print(f"1. '{string_int}' -> {converted_int} (type: {type(converted_int).__name__})")

# 2. String ke float
converted_float = float(string_float)
print(f"2. '{string_float}' -> {converted_float} (type: {type(converted_float).__name__})")

# 3. Integer ke string
converted_str = str(int_value)
print(f"3. {int_value} -> '{converted_str}' (type: {type(converted_str).__name__})")

# 4. Float ke integer
converted_int_from_float = int(float_value)
print(f"4. {float_value} -> {converted_int_from_float} (type: {type(converted_int_from_float).__name__})")

# 5. String ke boolean
converted_bool = string_bool == "True"  # Manual conversion
print(f"5. '{string_bool}' -> {converted_bool} (type: {type(converted_bool).__name__})")

# SOLUSI LATIHAN 5: Boolean Logic
print("\n=== SOLUSI LATIHAN 5: BOOLEAN LOGIC ===")

umur_person = 25
nilai_ujian = 85

# 1. Bisa menonton film R-rated
bisa_r_rated = umur_person >= 17
print(f"1. Bisa nonton R-rated (umur {umur_person}): {bisa_r_rated}")

# 2. Diskon senior
diskon_senior = umur_person >= 60
print(f"2. Dapat diskon senior (umur {umur_person}): {diskon_senior}")

# 3. Usia produktif
usia_produktif = 18 <= umur_person <= 64
print(f"3. Usia produktif (18-64, umur {umur_person}): {usia_produktif}")

# 4. Lulus ujian
lulus_ujian = nilai_ujian >= 70
print(f"4. Lulus ujian (nilai {nilai_ujian}): {lulus_ujian}")

# SOLUSI LATIHAN 6: Multiple Assignment dan Swapping
print("\n=== SOLUSI LATIHAN 6: MULTIPLE ASSIGNMENT ===")

# 1. Multiple assignment
a, b, c = 100, 200, 300
print(f"1. Multiple assignment: a={a}, b={b}, c={c}")

# 2. Same value assignment
x = y = z = 50
print(f"2. Same value assignment: x={x}, y={y}, z={z}")

# 3. Swapping
p = 10
q = 20
print(f"Sebelum swap: p={p}, q={q}")
p, q = q, p  # Python swap
print(f"Setelah swap: p={p}, q={q}")

# SOLUSI LATIHAN 7: Input dari User (Simulasi)
print("\n=== SOLUSI LATIHAN 7: INPUT DARI USER (SIMULASI) ===")

# Simulasi input (dalam praktik nyata, gunakan input())
nama_user = "Alice"
umur_user = 23
tinggi_user = 168.0
is_mahasiswa_user = True

print("=== RINGKASAN USER ===")
print(f"Nama: {nama_user}")
print(f"Umur: {umur_user} tahun")
print(f"Tinggi: {tinggi_user} cm")
print(f"Status: {'Mahasiswa' if is_mahasiswa_user else 'Bukan Mahasiswa'}")

# SOLUSI LATIHAN 8: Sistem Penilaian
print("\n=== SOLUSI LATIHAN 8: SISTEM PENILAIAN ===")

nilai_siswa1 = 95
nilai_siswa2 = 78
nilai_siswa3 = 65

def tentukan_grade_dan_status(nilai):
    # Tentukan grade
    if nilai >= 90:
        grade = "A"
    elif nilai >= 80:
        grade = "B"
    elif nilai >= 70:
        grade = "C"
    elif nilai >= 60:
        grade = "D"
    else:
        grade = "F"
    
    # Tentukan status
    status = "Lulus" if nilai >= 70 else "Tidak Lulus"
    
    return grade, status

# Proses setiap siswa
for i, nilai in enumerate([nilai_siswa1, nilai_siswa2, nilai_siswa3], 1):
    grade, status = tentukan_grade_dan_status(nilai)
    print(f"Siswa {i}: Nilai={nilai}, Grade={grade}, Status={status}")

# SOLUSI LATIHAN 9: Format String Advanced
print("\n=== SOLUSI LATIHAN 9: FORMAT STRING ===")

nama_produk = "Smartphone"
harga_asli = 1500000
diskon_persen = 15

# Hitung harga setelah diskon
harga_diskon = harga_asli * (1 - diskon_persen / 100)
status_harga = "mahal" if harga_asli > 1000000 else "murah"

# F-string format
print("=== F-STRING FORMAT ===")
print(f"Produk: {nama_produk}")
print(f"Harga Asli: Rp {harga_asli:,}")
print(f"Diskon: {diskon_persen}%")
print(f"Harga Setelah Diskon: Rp {harga_diskon:,.0f}")
print(f"Kategori: {status_harga}")

# .format() method
print("\n=== .FORMAT() METHOD ===")
print("Produk: {}".format(nama_produk))
print("Harga Asli: Rp {:,}".format(harga_asli))
print("Diskon: {}%".format(diskon_persen))
print("Harga Setelah Diskon: Rp {:,.0f}".format(harga_diskon))

# % formatting (old style)
print("\n=== % FORMATTING ===")
print("Produk: %s" % nama_produk)
print("Harga Asli: Rp %s" % f"{harga_asli:,}")
print("Diskon: %d%%" % diskon_persen)

# SOLUSI LATIHAN 10: Variable Naming
print("\n=== SOLUSI LATIHAN 10: VARIABLE NAMING ===")

# Variable dengan nama yang benar
nama_kedua = "John"        # Was: 2nama
kelas = "A"               # Was: class
umur_saya_fix = 25        # Was: my-age
nama_depan_fix = "Sarah"  # Was: FIRSTNAME (for variable, use lowercase)
temp_value = 36.5         # Was: temp_Value (consistent snake_case)

print("Variable dengan nama yang diperbaiki:")
print(f"nama_kedua: {nama_kedua}")
print(f"kelas: {kelas}")
print(f"umur_saya_fix: {umur_saya_fix}")
print(f"nama_depan_fix: {nama_depan_fix}")
print(f"temp_value: {temp_value}")

# Konstanta (gunakan UPPER_CASE)
MAX_RETRY = 3
DEFAULT_TIMEOUT = 30
API_VERSION = "v1.0"

print("\nKonstanta:")
print(f"MAX_RETRY: {MAX_RETRY}")
print(f"DEFAULT_TIMEOUT: {DEFAULT_TIMEOUT}")
print(f"API_VERSION: {API_VERSION}")

print("\n" + "="*50)
print("🎉 Selamat! Anda telah menyelesaikan Modul 2!")
print("Lanjutkan ke Modul 3 untuk mempelajari Operators.")
print("="*50)