"""
Modul 2: Contoh Variables dan Data Types
========================================

File ini berisi contoh-contoh penggunaan variables dan tipe data dasar dalam Python.
"""

print("=== MODUL 2: VARIABLES DAN DATA TYPES ===\n")

# 1. VARIABLE DECLARATION
print("1. DEKLARASI VARIABLE")
print("-" * 25)

# Berbagai tipe variable
nama = "John Doe"
umur = 25
tinggi = 175.5
is_student = True
nilai = None

print(f"Nama: {nama}")
print(f"Umur: {umur}")
print(f"Tinggi: {tinggi} cm")
print(f"Status mahasiswa: {is_student}")
print(f"Nilai: {nilai}")

# 2. TIPE DATA STRING
print("\n2. TIPE DATA STRING")
print("-" * 20)

first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name

print(f"Nama depan: {first_name}")
print(f"Nama belakang: {last_name}")
print(f"Nama lengkap: {full_name}")

# String methods
print(f"Uppercase: {full_name.upper()}")
print(f"Lowercase: {full_name.lower()}")
print(f"Title case: {full_name.title()}")
print(f"Panjang nama: {len(full_name)} karakter")

# Multi-line string
alamat = """Jl. Merdeka No. 123
Jakarta Pusat
DKI Jakarta 10110"""
print(f"Alamat:\n{alamat}")

# 3. TIPE DATA NUMERIC
print("\n3. TIPE DATA NUMERIC")
print("-" * 21)

# Integer
jumlah_siswa = 30
tahun_lahir = 1998
suhu_celsius = -5

print(f"Jumlah siswa: {jumlah_siswa}")
print(f"Tahun lahir: {tahun_lahir}")
print(f"Suhu: {suhu_celsius}°C")

# Float
pi = 3.14159
berat_badan = 65.5
harga = 125.99

print(f"Pi: {pi}")
print(f"Berat badan: {berat_badan} kg")
print(f"Harga: Rp {harga}")

# Scientific notation
populasi = 2.7e8  # 270,000,000
molekul = 6.022e23  # Avogadro's number

print(f"Populasi: {populasi:,.0f}")
print(f"Bilangan Avogadro: {molekul:.2e}")

# 4. TIPE DATA BOOLEAN
print("\n4. TIPE DATA BOOLEAN")
print("-" * 21)

is_married = False
has_children = True
is_employed = True

print(f"Menikah: {is_married}")
print(f"Punya anak: {has_children}")
print(f"Bekerja: {is_employed}")

# Boolean dari comparison
age = 25
is_adult = age >= 18
is_senior = age >= 60

print(f"Dewasa (>= 18): {is_adult}")
print(f"Senior (>= 60): {is_senior}")

# 5. TYPE CHECKING
print("\n5. MENGECEK TIPE DATA")
print("-" * 23)

variables = [nama, umur, tinggi, is_student, nilai]
var_names = ["nama", "umur", "tinggi", "is_student", "nilai"]

for var_name, var_value in zip(var_names, variables):
    print(f"{var_name}: {var_value} -> {type(var_value).__name__}")

# 6. TYPE CONVERSION
print("\n6. KONVERSI TIPE DATA")
print("-" * 22)

# String to number
angka_string = "123"
angka_integer = int(angka_string)
angka_float = float(angka_string)

print(f"String '{angka_string}' -> int: {angka_integer}")
print(f"String '{angka_string}' -> float: {angka_float}")

# Number to string
nilai_angka = 456
nilai_string = str(nilai_angka)
print(f"Integer {nilai_angka} -> string: '{nilai_string}'")

# Float to integer (truncation)
nilai_float = 78.9
nilai_int = int(nilai_float)
print(f"Float {nilai_float} -> int: {nilai_int} (decimal truncated)")

# Boolean conversion
print(f"bool(0): {bool(0)}")
print(f"bool(1): {bool(1)}")
print(f"bool(''): {bool('')}")
print(f"bool('hello'): {bool('hello')}")
print(f"bool([]): {bool([])}")
print(f"bool([1,2,3]): {bool([1,2,3])}")

# 7. MULTIPLE ASSIGNMENT
print("\n7. MULTIPLE ASSIGNMENT")
print("-" * 24)

# Assign multiple variables
x, y, z = 10, 20, 30
print(f"x={x}, y={y}, z={z}")

# Same value to multiple variables
a = b = c = 100
print(f"a={a}, b={b}, c={c}")

# Swapping values
print(f"Sebelum swap: a={a}, b={b}")
a, b = b, a
print(f"Setelah swap: a={a}, b={b}")

# 8. KONSTANTA
print("\n8. KONSTANTA (CONVENTION)")
print("-" * 27)

PI = 3.14159
GRAVITASI = 9.8
MAX_STUDENTS = 50
DATABASE_URL = "localhost:5432"

print(f"PI: {PI}")
print(f"Gravitasi: {GRAVITASI} m/s²")
print(f"Max students: {MAX_STUDENTS}")
print(f"Database URL: {DATABASE_URL}")

# 9. NAMING CONVENTIONS
print("\n9. NAMING CONVENTIONS")
print("-" * 23)

# Snake case (recommended for Python)
nama_lengkap = "John Doe Smith"
nilai_rata_rata = 85.5
is_data_valid = True

print("Snake case examples:")
print(f"  nama_lengkap: {nama_lengkap}")
print(f"  nilai_rata_rata: {nilai_rata_rata}")
print(f"  is_data_valid: {is_data_valid}")

# 10. PRACTICAL EXAMPLES
print("\n10. CONTOH PRAKTIS")
print("-" * 19)

# Student data
student_name = "Alice Johnson"
student_id = "2024001"
gpa = 3.75
is_scholarship = gpa >= 3.5
semester = 6

print("=== DATA MAHASISWA ===")
print(f"Nama: {student_name}")
print(f"NIM: {student_id}")
print(f"IPK: {gpa}")
print(f"Beasiswa: {'Ya' if is_scholarship else 'Tidak'}")
print(f"Semester: {semester}")

# Calculate remaining semesters
total_semesters = 8
remaining_semesters = total_semesters - semester
print(f"Sisa semester: {remaining_semesters}")

# Product information
product_name = "Laptop Gaming"
price = 15000000
discount_percent = 10
final_price = price * (1 - discount_percent / 100)

print("\n=== INFO PRODUK ===")
print(f"Produk: {product_name}")
print(f"Harga asli: Rp {price:,}")
print(f"Diskon: {discount_percent}%")
print(f"Harga final: Rp {final_price:,.0f}")

print("\n" + "="*50)
print("✅ Contoh variables dan data types selesai!")
print("Lanjutkan ke exercises.py untuk latihan.")
print("="*50)