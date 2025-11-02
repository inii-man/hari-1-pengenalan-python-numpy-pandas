"""
Modul 6: Latihan Functions
==========================

Latihan untuk menguasai penggunaan functions dalam Python.
"""

print("=== LATIHAN MODUL 6: FUNCTIONS ===\n")

# LATIHAN 1: Basic Functions
print("LATIHAN 1: Basic Functions")
print("-" * 26)
print("Buat function untuk:")
print("a. Menyapa dengan nama")
print("b. Menghitung luas persegi panjang")
print("c. Mengecek apakah angka positif")

def sapa_user(nama):
    # TODO: Buat function yang menyapa user dengan nama
    pass

def luas_persegi_panjang(panjang, lebar):
    # TODO: Hitung luas persegi panjang
    pass

def is_positif(angka):
    # TODO: Return True jika angka positif, False jika tidak
    pass

# Test functions
try:
    print(f"Sapa: {sapa_user('Alice')}")
    print(f"Luas 5x3: {luas_persegi_panjang(5, 3)}")
    print(f"Is 10 positif: {is_positif(10)}")
    print(f"Is -5 positif: {is_positif(-5)}")
except:
    print("❌ Belum implementasi - silakan lengkapi functions di atas")

# LATIHAN 2: Functions dengan Default Parameters
print("\nLATIHAN 2: Default Parameters")
print("-" * 29)
print("Buat function dengan default values:")

def buat_greeting(nama, waktu="pagi", bahasa="indonesia"):
    # TODO: Buat greeting berdasarkan nama, waktu, dan bahasa
    # Contoh: greeting("Alice", "siang", "english") -> "Good afternoon, Alice!"
    # Default: greeting("Alice") -> "Selamat pagi, Alice!"
    pass

def hitung_gaji(gaji_pokok, tunjangan=0, bonus=0):
    # TODO: Hitung total gaji = gaji_pokok + tunjangan + bonus
    pass

# Test functions
try:
    print(f"Greeting 1: {buat_greeting('Alice')}")
    print(f"Greeting 2: {buat_greeting('Bob', 'malam')}")
    print(f"Gaji 1: {hitung_gaji(5000000)}")
    print(f"Gaji 2: {hitung_gaji(5000000, 1000000, 500000)}")
except:
    print("❌ Belum implementasi")

# LATIHAN 3: Variable Arguments (*args)
print("\nLATIHAN 3: Variable Arguments")
print("-" * 28)
print("Buat functions yang menerima variable arguments:")

def hitung_rata_rata(*nilai):
    # TODO: Hitung rata-rata dari sejumlah nilai
    # Jika tidak ada nilai, return 0
    pass

def cari_maksimum(*angka):
    # TODO: Cari nilai maksimum dari sekumpulan angka
    # Jika tidak ada angka, return None
    pass

def gabung_string(*kata, separator=" "):
    # TODO: Gabungkan semua kata dengan separator
    pass

# Test functions
try:
    print(f"Rata-rata 80,85,90: {hitung_rata_rata(80, 85, 90)}")
    print(f"Maksimum 5,2,8,1,9: {cari_maksimum(5, 2, 8, 1, 9)}")
    print(f"Gabung kata: {gabung_string('Python', 'adalah', 'hebat')}")
    print(f"Gabung dengan '-': {gabung_string('a', 'b', 'c', separator='-')}")
except:
    print("❌ Belum implementasi")

# LATIHAN 4: Keyword Arguments (**kwargs)
print("\nLATIHAN 4: Keyword Arguments")
print("-" * 27)
print("Buat functions dengan **kwargs:")

def buat_biodata(**info):
    # TODO: Buat string biodata dari keyword arguments
    # Format: "Nama: Alice, Umur: 25, Kota: Jakarta"
    pass

def konfigurasi_database(**config):
    # TODO: Validasi dan format konfigurasi database
    # Required: host, database
    # Optional: port (default 5432), user (default 'admin')
    pass

# Test functions
try:
    bio = buat_biodata(nama="Alice", umur=25, kota="Jakarta", pekerjaan="Developer")
    print(f"Biodata: {bio}")
    
    db_config = konfigurasi_database(host="localhost", database="myapp", port=3306)
    print(f"DB Config: {db_config}")
except:
    print("❌ Belum implementasi")

# LATIHAN 5: Lambda Functions
print("\nLATIHAN 5: Lambda Functions")
print("-" * 23)
print("Buat lambda functions untuk:")

# TODO: Buat lambda untuk mengalikan dengan 3
kali_tiga = None  # lambda x: ?

# TODO: Buat lambda untuk mengecek apakah string berisi lebih dari 5 karakter
panjang_lebih_5 = None  # lambda s: ?

# TODO: Buat lambda untuk menjumlahkan dua angka dan mengalikan dengan 2
tambah_kali_dua = None  # lambda a, b: ?

# Test lambdas
try:
    print(f"5 x 3: {kali_tiga(5)}")
    print(f"'hello' > 5 char: {panjang_lebih_5('hello')}")
    print(f"'programming' > 5 char: {panjang_lebih_5('programming')}")
    print(f"(3+4) x 2: {tambah_kali_dua(3, 4)}")
except:
    print("❌ Belum implementasi lambda functions")

# LATIHAN 6: Recursion
print("\nLATIHAN 6: Recursion")
print("-" * 16)
print("Buat recursive functions:")

def hitung_pangkat(base, exp):
    # TODO: Hitung base^exp menggunakan recursion
    # Base case: exp == 0 -> return 1
    # Recursive case: base * hitung_pangkat(base, exp-1)
    pass

def jumlah_digit(n):
    # TODO: Hitung jumlah digit dari angka n
    # Contoh: jumlah_digit(123) -> 1+2+3 = 6
    # Base case: n < 10 -> return n
    pass

def palindrome_check(s):
    # TODO: Cek apakah string s adalah palindrome (recursively)
    # Base case: len(s) <= 1 -> True
    # Recursive: first == last and palindrome_check(middle)
    pass

# Test recursive functions
try:
    print(f"2^5: {hitung_pangkat(2, 5)}")
    print(f"Jumlah digit 123: {jumlah_digit(123)}")
    print(f"'katak' palindrome: {palindrome_check('katak')}")
    print(f"'python' palindrome: {palindrome_check('python')}")
except:
    print("❌ Belum implementasi recursive functions")

# LATIHAN 7: Higher-Order Functions
print("\nLATIHAN 7: Higher-Order Functions")
print("-" * 30)
print("Functions yang menerima/mengembalikan functions:")

def apply_operation(numbers, operation):
    # TODO: Apply operation ke setiap number dalam list
    # Return list hasil operasi
    pass

def create_validator(min_val, max_val):
    # TODO: Return function yang validate apakah nilai dalam range
    # Return lambda yang check min_val <= x <= max_val
    pass

def compose_functions(f1, f2):
    # TODO: Return function yang menerapkan f1 kemudian f2
    # Return lambda x: f2(f1(x))
    pass

# Test higher-order functions
try:
    numbers = [1, 2, 3, 4, 5]
    squared = apply_operation(numbers, lambda x: x**2)
    print(f"Squared {numbers}: {squared}")
    
    age_validator = create_validator(18, 65)
    print(f"Age 25 valid: {age_validator(25)}")
    print(f"Age 15 valid: {age_validator(15)}")
    
    add_five = lambda x: x + 5
    multiply_two = lambda x: x * 2
    combined = compose_functions(add_five, multiply_two)
    print(f"(3+5)*2: {combined(3)}")
except:
    print("❌ Belum implementasi higher-order functions")

# LATIHAN 8: Error Handling dalam Functions
print("\nLATIHAN 8: Error Handling")
print("-" * 22)
print("Functions dengan error handling:")

def safe_divide(a, b):
    # TODO: Bagi a dengan b, handle division by zero
    # Return tuple (result, error_message)
    # Jika berhasil: (result, None)
    # Jika error: (None, error_message)
    pass

def parse_int_list(string_list):
    # TODO: Convert list of strings ke list of integers
    # Skip strings yang tidak bisa diconvert
    # Return tuple (converted_list, skipped_items)
    pass

def safe_access_dict(dictionary, *keys):
    # TODO: Akses nested dictionary dengan safe access
    # Return value jika semua keys ada, None jika ada yang missing
    # Contoh: safe_access_dict({"a": {"b": 1}}, "a", "b") -> 1
    pass

# Test error handling
try:
    result, error = safe_divide(10, 2)
    print(f"10/2: {result}, error: {error}")
    
    result, error = safe_divide(10, 0)
    print(f"10/0: {result}, error: {error}")
    
    converted, skipped = parse_int_list(["1", "2", "abc", "4", "xyz"])
    print(f"Converted: {converted}, Skipped: {skipped}")
    
    data = {"user": {"profile": {"name": "Alice"}}}
    name = safe_access_dict(data, "user", "profile", "name")
    print(f"Name: {name}")
except:
    print("❌ Belum implementasi error handling")

# LATIHAN 9: Practical Applications
print("\nLATIHAN 9: Practical Applications")
print("-" * 30)
print("Aplikasi praktis functions:")

def password_generator(length=8, include_numbers=True, include_symbols=False):
    # TODO: Generate random password
    # Use string module: string.ascii_letters, string.digits, string.punctuation
    pass

def format_currency(amount, currency="IDR"):
    # TODO: Format amount sebagai currency
    # IDR: Rp 1.000.000
    # USD: $1,000.00
    pass

def calculate_tax(income, brackets=None):
    # TODO: Hitung pajak berdasarkan tax brackets
    # Default brackets untuk Indonesia (simplified):
    # 0-50jt: 5%, 50-250jt: 15%, 250jt+: 25%
    pass

# Test practical functions
try:
    # password = password_generator(12, True, True)
    # print(f"Generated password: {password}")
    
    formatted = format_currency(1000000)
    print(f"Formatted: {formatted}")
    
    tax = calculate_tax(100000000)  # 100 juta
    print(f"Tax for 100M: {tax}")
except:
    print("❌ Belum implementasi practical functions")

# LATIHAN 10: Function Documentation dan Testing
print("\nLATIHAN 10: Documentation & Testing")
print("-" * 35)
print("Buat function dengan dokumentasi lengkap:")

def calculate_bmi(weight, height):
    """
    TODO: Lengkapi docstring ini:
    
    Menghitung Body Mass Index (BMI).
    
    Args:
        weight (?): Berat badan dalam ?
        height (?): Tinggi badan dalam ?
    
    Returns:
        ?: BMI value dan kategori
        
    Raises:
        ?: Kondisi yang menyebabkan error
        
    Example:
        >>> calculate_bmi(70, 1.75)
        ?
    """
    # TODO: Implementasi calculate_bmi
    # Formula: BMI = weight / (height^2)
    # Kategori: <18.5 Underweight, 18.5-24.9 Normal, 25-29.9 Overweight, >=30 Obese
    pass

def test_calculate_bmi():
    """Function untuk test calculate_bmi"""
    # TODO: Buat test cases untuk calculate_bmi
    test_cases = [
        # (weight, height, expected_category)
        # Tambahkan beberapa test cases
    ]
    
    for weight, height, expected in test_cases:
        try:
            bmi, category = calculate_bmi(weight, height)
            if category == expected:
                print(f"✅ Test passed: BMI({weight}, {height}) = {category}")
            else:
                print(f"❌ Test failed: Expected {expected}, got {category}")
        except Exception as e:
            print(f"❌ Error in test: {e}")

# Run tests
print("Running BMI tests:")
test_calculate_bmi()

print("\n" + "="*50)
print("📝 TUGAS LATIHAN:")
print("1. Lengkapi semua function yang bertanda TODO")
print("2. Test setiap function dengan berbagai input")
print("3. Buat error handling untuk edge cases")
print("4. Tambahkan docstring untuk setiap function")
print("5. Cek solutions.py untuk pembahasan")
print("="*50)