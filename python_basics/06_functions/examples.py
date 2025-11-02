"""
Modul 6: Contoh Functions
========================

File ini berisi contoh-contoh penggunaan functions dalam Python.
"""

print("=== MODUL 6: FUNCTIONS ===\n")

# 1. BASIC FUNCTION DEFINITION
print("1. BASIC FUNCTION DEFINITION")
print("-" * 28)

def sapa():
    """Function sederhana tanpa parameter"""
    print("Halo, selamat datang di Python!")

def sapa_nama(nama):
    """Function dengan satu parameter"""
    print(f"Halo, {nama}! Selamat belajar Python!")

# Memanggil functions
sapa()
sapa_nama("Alice")

# 2. FUNCTIONS WITH RETURN VALUES
print("\n2. FUNCTIONS WITH RETURN VALUES")
print("-" * 32)

def tambah(a, b):
    """Menambahkan dua angka"""
    return a + b

def kuadrat(x):
    """Mengembalikan kuadrat dari x"""
    return x ** 2

def is_genap(angka):
    """Mengecek apakah angka genap"""
    return angka % 2 == 0

# Menggunakan return values
hasil_tambah = tambah(5, 3)
hasil_kuadrat = kuadrat(4)
cek_genap = is_genap(10)

print(f"5 + 3 = {hasil_tambah}")
print(f"4² = {hasil_kuadrat}")
print(f"10 adalah genap: {cek_genap}")

# 3. DEFAULT PARAMETERS
print("\n3. DEFAULT PARAMETERS")
print("-" * 21)

def perkenalan(nama, umur=25, kota="Jakarta"):
    """Function dengan default parameters"""
    return f"Nama: {nama}, Umur: {umur}, Kota: {kota}"

# Berbagai cara pemanggilan
print(perkenalan("Alice"))
print(perkenalan("Bob", 30))
print(perkenalan("Charlie", 28, "Bandung"))

def hitung_diskon(harga, diskon=0.1):
    """Menghitung harga setelah diskon"""
    harga_diskon = harga * (1 - diskon)
    return harga_diskon

print(f"Harga Rp100,000 dengan diskon default: Rp{hitung_diskon(100000):,.0f}")
print(f"Harga Rp100,000 dengan diskon 20%: Rp{hitung_diskon(100000, 0.2):,.0f}")

# 4. KEYWORD ARGUMENTS
print("\n4. KEYWORD ARGUMENTS")
print("-" * 20)

def buat_profil(nama, umur, pekerjaan, kota):
    """Membuat profil dengan keyword arguments"""
    return {
        "nama": nama,
        "umur": umur,
        "pekerjaan": pekerjaan,
        "kota": kota
    }

# Positional arguments
profil1 = buat_profil("Alice", 25, "Developer", "Jakarta")

# Keyword arguments
profil2 = buat_profil(nama="Bob", kota="Bandung", umur=30, pekerjaan="Designer")

# Mixed arguments
profil3 = buat_profil("Charlie", umur=28, pekerjaan="Manager", kota="Surabaya")

print(f"Profil 1: {profil1}")
print(f"Profil 2: {profil2}")
print(f"Profil 3: {profil3}")

# 5. VARIABLE ARGUMENTS (*args)
print("\n5. VARIABLE ARGUMENTS (*args)")
print("-" * 29)

def jumlahkan(*angka):
    """Menjumlahkan sejumlah angka"""
    total = 0
    for num in angka:
        total += num
    return total

def rata_rata(*nilai):
    """Menghitung rata-rata dari sejumlah nilai"""
    if len(nilai) == 0:
        return 0
    return sum(nilai) / len(nilai)

print(f"Jumlah 1,2,3: {jumlahkan(1, 2, 3)}")
print(f"Jumlah 1,2,3,4,5: {jumlahkan(1, 2, 3, 4, 5)}")
print(f"Rata-rata 80,85,90: {rata_rata(80, 85, 90)}")

# 6. KEYWORD VARIABLE ARGUMENTS (**kwargs)
print("\n6. KEYWORD VARIABLE ARGUMENTS (**kwargs)")
print("-" * 38)

def info_mahasiswa(**data):
    """Menampilkan informasi mahasiswa"""
    print("=== Info Mahasiswa ===")
    for key, value in data.items():
        print(f"{key.title()}: {value}")

def buat_koneksi_db(**config):
    """Simulasi koneksi database dengan config"""
    print("Koneksi Database:")
    for key, value in config.items():
        print(f"  {key}: {value}")

info_mahasiswa(nama="Alice", umur=20, jurusan="Informatika", ipk=3.75)
print()
buat_koneksi_db(host="localhost", port=5432, database="mydb", user="admin")

# 7. COMBINING *args AND **kwargs
print("\n7. COMBINING *args AND **kwargs")
print("-" * 32)

def fungsi_fleksibel(wajib, *args, **kwargs):
    """Function dengan semua jenis parameter"""
    print(f"Parameter wajib: {wajib}")
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")

fungsi_fleksibel("test", 1, 2, 3, nama="Alice", umur=25)

def log_message(level, *messages, **metadata):
    """Logging function dengan berbagai parameter"""
    print(f"[{level.upper()}] {' '.join(str(msg) for msg in messages)}")
    if metadata:
        print(f"Metadata: {metadata}")

print()
log_message("info", "User", "logged", "in", user_id=123, ip="192.168.1.1")

# 8. VARIABLE SCOPE
print("\n8. VARIABLE SCOPE")
print("-" * 18)

# Global variable
counter = 0

def increment_global():
    """Menggunakan global variable"""
    global counter
    counter += 1
    return counter

def test_local_scope():
    """Testing local scope"""
    local_var = "Ini variable lokal"
    return local_var

print(f"Counter awal: {counter}")
print(f"Setelah increment: {increment_global()}")
print(f"Counter sekarang: {counter}")
print(f"Local variable: {test_local_scope()}")

# 9. LAMBDA FUNCTIONS
print("\n9. LAMBDA FUNCTIONS")
print("-" * 19)

# Basic lambda
kuadrat_lambda = lambda x: x ** 2
tambah_lambda = lambda a, b: a + b

print(f"Kuadrat 5: {kuadrat_lambda(5)}")
print(f"Tambah 3+4: {tambah_lambda(3, 4)}")

# Lambda dengan map, filter
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x ** 2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))

print(f"Kuadrat dari {numbers}: {squares}")
print(f"Bilangan genap dari {numbers}: {evens}")

# Lambda dalam function
def buat_pengali(n):
    """Mengembalikan function pengali"""
    return lambda x: x * n

kali_dua = buat_pengali(2)
kali_tiga = buat_pengali(3)

print(f"5 x 2 = {kali_dua(5)}")
print(f"5 x 3 = {kali_tiga(5)}")

# 10. RECURSION
print("\n10. RECURSION")
print("-" * 13)

def faktorial(n):
    """Menghitung faktorial menggunakan recursion"""
    if n <= 1:
        return 1
    else:
        return n * faktorial(n - 1)

def fibonacci(n):
    """Menghitung fibonacci ke-n"""
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

def countdown(n):
    """Countdown menggunakan recursion"""
    if n <= 0:
        print("🚀 Blast off!")
    else:
        print(f"T-{n}")
        countdown(n - 1)

print(f"5! = {faktorial(5)}")
print(f"Fibonacci ke-7: {fibonacci(7)}")
print("Countdown:")
countdown(3)

# 11. DOCSTRINGS AND HELP
print("\n11. DOCSTRINGS AND HELP")
print("-" * 23)

def hitung_luas_lingkaran(radius):
    """
    Menghitung luas lingkaran berdasarkan radius.
    
    Args:
        radius (float): Jari-jari lingkaran dalam cm
    
    Returns:
        float: Luas lingkaran dalam cm²
        
    Example:
        >>> hitung_luas_lingkaran(5)
        78.54
    """
    import math
    return math.pi * radius ** 2

# Mengakses docstring
print("Docstring function:")
print(hitung_luas_lingkaran.__doc__)

luas = hitung_luas_lingkaran(7)
print(f"Luas lingkaran radius 7cm: {luas:.2f} cm²")

# 12. PRACTICAL EXAMPLES
print("\n12. PRACTICAL EXAMPLES")
print("-" * 22)

def kalkulator(operasi, a, b):
    """Kalkulator sederhana"""
    operasi_map = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y if y != 0 else "Error: Pembagian dengan nol"
    }
    
    if operasi in operasi_map:
        return operasi_map[operasi](a, b)
    else:
        return "Error: Operasi tidak valid"

def validasi_password(password):
    """Validasi kekuatan password"""
    kriteria = {
        "panjang": len(password) >= 8,
        "huruf_besar": any(c.isupper() for c in password),
        "huruf_kecil": any(c.islower() for c in password),
        "angka": any(c.isdigit() for c in password),
        "simbol": any(c in "!@#$%^&*()_+-=" for c in password)
    }
    
    skor = sum(kriteria.values())
    
    if skor == 5:
        kekuatan = "Sangat Kuat"
    elif skor >= 3:
        kekuatan = "Kuat"
    elif skor >= 2:
        kekuatan = "Sedang"
    else:
        kekuatan = "Lemah"
    
    return kekuatan, kriteria

# Test kalkulator
print("Kalkulator:")
print(f"10 + 5 = {kalkulator('+', 10, 5)}")
print(f"10 / 0 = {kalkulator('/', 10, 0)}")

# Test password validator
print("\nValidasi Password:")
passwords = ["abc123", "Password123", "Pass123!", "MyP@ssw0rd"]
for pwd in passwords:
    kekuatan, kriteria = validasi_password(pwd)
    print(f"'{pwd}': {kekuatan}")

print("\n" + "="*50)
print("✅ Contoh functions selesai!")
print("Lanjutkan ke exercises.py untuk latihan.")
print("="*50)