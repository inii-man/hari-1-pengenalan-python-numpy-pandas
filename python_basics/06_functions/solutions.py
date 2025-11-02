"""
Modul 6: Solusi Functions
=========================

Solusi lengkap untuk latihan functions dalam Python.
"""

print("=== SOLUSI MODUL 6: FUNCTIONS ===\n")

# SOLUSI 1: Basic Functions
print("SOLUSI 1: Basic Functions")
print("-" * 25)

def sapa_user(nama):
    """Menyapa user dengan nama"""
    return f"Halo, {nama}! Selamat datang di dunia Python!"

def luas_persegi_panjang(panjang, lebar):
    """Menghitung luas persegi panjang"""
    return panjang * lebar

def is_positif(angka):
    """Mengecek apakah angka positif"""
    return angka > 0

# Test functions
print(f"Sapa: {sapa_user('Alice')}")
print(f"Luas 5x3: {luas_persegi_panjang(5, 3)}")
print(f"Is 10 positif: {is_positif(10)}")
print(f"Is -5 positif: {is_positif(-5)}")

# SOLUSI 2: Functions dengan Default Parameters
print("\nSOLUSI 2: Default Parameters")
print("-" * 28)

def buat_greeting(nama, waktu="pagi", bahasa="indonesia"):
    """Membuat greeting berdasarkan nama, waktu, dan bahasa"""
    greetings = {
        "indonesia": {
            "pagi": f"Selamat pagi, {nama}!",
            "siang": f"Selamat siang, {nama}!",
            "sore": f"Selamat sore, {nama}!",
            "malam": f"Selamat malam, {nama}!"
        },
        "english": {
            "pagi": f"Good morning, {nama}!",
            "siang": f"Good afternoon, {nama}!",
            "sore": f"Good evening, {nama}!",
            "malam": f"Good night, {nama}!"
        }
    }
    
    return greetings.get(bahasa, greetings["indonesia"]).get(waktu, f"Halo, {nama}!")

def hitung_gaji(gaji_pokok, tunjangan=0, bonus=0):
    """Menghitung total gaji"""
    return gaji_pokok + tunjangan + bonus

# Test functions
print(f"Greeting 1: {buat_greeting('Alice')}")
print(f"Greeting 2: {buat_greeting('Bob', 'malam')}")
print(f"Greeting 3: {buat_greeting('Charlie', 'siang', 'english')}")
print(f"Gaji 1: Rp{hitung_gaji(5000000):,}")
print(f"Gaji 2: Rp{hitung_gaji(5000000, 1000000, 500000):,}")

# SOLUSI 3: Variable Arguments (*args)
print("\nSOLUSI 3: Variable Arguments")
print("-" * 27)

def hitung_rata_rata(*nilai):
    """Menghitung rata-rata dari sejumlah nilai"""
    if len(nilai) == 0:
        return 0
    return sum(nilai) / len(nilai)

def cari_maksimum(*angka):
    """Mencari nilai maksimum dari sekumpulan angka"""
    if len(angka) == 0:
        return None
    return max(angka)

def gabung_string(*kata, separator=" "):
    """Menggabungkan semua kata dengan separator"""
    return separator.join(str(k) for k in kata)

# Test functions
print(f"Rata-rata 80,85,90: {hitung_rata_rata(80, 85, 90)}")
print(f"Rata-rata kosong: {hitung_rata_rata()}")
print(f"Maksimum 5,2,8,1,9: {cari_maksimum(5, 2, 8, 1, 9)}")
print(f"Maksimum kosong: {cari_maksimum()}")
print(f"Gabung kata: {gabung_string('Python', 'adalah', 'hebat')}")
print(f"Gabung dengan '-': {gabung_string('a', 'b', 'c', separator='-')}")

# SOLUSI 4: Keyword Arguments (**kwargs)
print("\nSOLUSI 4: Keyword Arguments")
print("-" * 26)

def buat_biodata(**info):
    """Membuat string biodata dari keyword arguments"""
    if not info:
        return "Biodata kosong"
    
    biodata_parts = []
    for key, value in info.items():
        biodata_parts.append(f"{key.title()}: {value}")
    
    return ", ".join(biodata_parts)

def konfigurasi_database(**config):
    """Validasi dan format konfigurasi database"""
    # Required fields
    required = ['host', 'database']
    
    # Check required fields
    for field in required:
        if field not in config:
            return f"Error: {field} diperlukan"
    
    # Set defaults
    config.setdefault('port', 5432)
    config.setdefault('user', 'admin')
    
    # Format configuration
    config_parts = []
    for key, value in config.items():
        config_parts.append(f"{key}: {value}")
    
    return "Database Config - " + ", ".join(config_parts)

# Test functions
bio = buat_biodata(nama="Alice", umur=25, kota="Jakarta", pekerjaan="Developer")
print(f"Biodata: {bio}")

db_config = konfigurasi_database(host="localhost", database="myapp", port=3306)
print(f"DB Config: {db_config}")

db_error = konfigurasi_database(host="localhost")
print(f"DB Error: {db_error}")

# SOLUSI 5: Lambda Functions
print("\nSOLUSI 5: Lambda Functions")
print("-" * 22)

# Lambda functions
kali_tiga = lambda x: x * 3
panjang_lebih_5 = lambda s: len(s) > 5
tambah_kali_dua = lambda a, b: (a + b) * 2

# Test lambdas
print(f"5 x 3: {kali_tiga(5)}")
print(f"'hello' > 5 char: {panjang_lebih_5('hello')}")
print(f"'programming' > 5 char: {panjang_lebih_5('programming')}")
print(f"(3+4) x 2: {tambah_kali_dua(3, 4)}")

# Lambda dengan map dan filter
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = [x**2 for x in numbers]  # List comprehension lebih baik dari map
evens = [x for x in numbers if x % 2 == 0]  # List comprehension lebih baik dari filter

print(f"Kuadrat dari {numbers[:5]}: {squares[:5]}")
print(f"Bilangan genap: {evens}")

# SOLUSI 6: Recursion
print("\nSOLUSI 6: Recursion")
print("-" * 15)

def hitung_pangkat(base, exp):
    """Menghitung base^exp menggunakan recursion"""
    if exp == 0:
        return 1
    elif exp < 0:
        return 1 / hitung_pangkat(base, -exp)
    else:
        return base * hitung_pangkat(base, exp - 1)

def jumlah_digit(n):
    """Menghitung jumlah digit dari angka n"""
    n = abs(n)  # Handle negative numbers
    if n < 10:
        return n
    else:
        return (n % 10) + jumlah_digit(n // 10)

def palindrome_check(s):
    """Mengecek apakah string s adalah palindrome"""
    s = s.lower().replace(" ", "")  # Normalize string
    
    if len(s) <= 1:
        return True
    elif s[0] != s[-1]:
        return False
    else:
        return palindrome_check(s[1:-1])

# Test recursive functions
print(f"2^5: {hitung_pangkat(2, 5)}")
print(f"3^0: {hitung_pangkat(3, 0)}")
print(f"Jumlah digit 123: {jumlah_digit(123)}")
print(f"Jumlah digit -456: {jumlah_digit(-456)}")
print(f"'katak' palindrome: {palindrome_check('katak')}")
print(f"'A man a plan a canal Panama' palindrome: {palindrome_check('A man a plan a canal Panama')}")
print(f"'python' palindrome: {palindrome_check('python')}")

# SOLUSI 7: Higher-Order Functions
print("\nSOLUSI 7: Higher-Order Functions")
print("-" * 29)

def apply_operation(numbers, operation):
    """Apply operation ke setiap number dalam list"""
    return [operation(num) for num in numbers]

def create_validator(min_val, max_val):
    """Return function yang validate apakah nilai dalam range"""
    return lambda x: min_val <= x <= max_val

def compose_functions(f1, f2):
    """Return function yang menerapkan f1 kemudian f2"""
    return lambda x: f2(f1(x))

# Test higher-order functions
test_numbers = [1, 2, 3, 4, 5]
squared = apply_operation(test_numbers, lambda x: x**2)
doubled = apply_operation(test_numbers, lambda x: x*2)

print(f"Original: {test_numbers}")
print(f"Squared: {squared}")
print(f"Doubled: {doubled}")

age_validator = create_validator(18, 65)
score_validator = create_validator(0, 100)

print(f"Age 25 valid: {age_validator(25)}")
print(f"Age 15 valid: {age_validator(15)}")
print(f"Score 85 valid: {score_validator(85)}")
print(f"Score 150 valid: {score_validator(150)}")

add_five = lambda x: x + 5
multiply_two = lambda x: x * 2
combined = compose_functions(add_five, multiply_two)

print(f"Original: 3")
print(f"Add 5: {add_five(3)}")
print(f"Then multiply 2: {combined(3)}")

# SOLUSI 8: Error Handling dalam Functions
print("\nSOLUSI 8: Error Handling")
print("-" * 21)

def safe_divide(a, b):
    """Membagi a dengan b dengan error handling"""
    try:
        result = a / b
        return result, None
    except ZeroDivisionError:
        return None, "Error: Pembagian dengan nol tidak diizinkan"
    except TypeError:
        return None, "Error: Input harus berupa angka"

def parse_int_list(string_list):
    """Convert list of strings ke list of integers"""
    converted = []
    skipped = []
    
    for item in string_list:
        try:
            converted.append(int(item))
        except (ValueError, TypeError):
            skipped.append(item)
    
    return converted, skipped

def safe_access_dict(dictionary, *keys):
    """Akses nested dictionary dengan safe access"""
    current = dictionary
    
    try:
        for key in keys:
            current = current[key]
        return current
    except (KeyError, TypeError):
        return None

# Test error handling
print("Testing safe_divide:")
result, error = safe_divide(10, 2)
print(f"  10/2: {result}, error: {error}")

result, error = safe_divide(10, 0)
print(f"  10/0: {result}, error: {error}")

result, error = safe_divide("10", 2)
print(f"  '10'/2: {result}, error: {error}")

print("\nTesting parse_int_list:")
converted, skipped = parse_int_list(["1", "2", "abc", "4", "xyz", "10"])
print(f"  Converted: {converted}")
print(f"  Skipped: {skipped}")

print("\nTesting safe_access_dict:")
data = {"user": {"profile": {"name": "Alice", "age": 25}}}
name = safe_access_dict(data, "user", "profile", "name")
age = safe_access_dict(data, "user", "profile", "age")
invalid = safe_access_dict(data, "user", "profile", "salary")
print(f"  Name: {name}")
print(f"  Age: {age}")
print(f"  Salary: {invalid}")

# SOLUSI 9: Practical Applications
print("\nSOLUSI 9: Practical Applications")
print("-" * 29)

def password_generator(length=8, include_numbers=True, include_symbols=False):
    """Generate random password"""
    import random
    import string
    
    chars = string.ascii_letters
    
    if include_numbers:
        chars += string.digits
    
    if include_symbols:
        chars += "!@#$%^&*()_+-="
    
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def format_currency(amount, currency="IDR"):
    """Format amount sebagai currency"""
    if currency == "IDR":
        return f"Rp {amount:,.0f}".replace(",", ".")
    elif currency == "USD":
        return f"${amount:,.2f}"
    elif currency == "EUR":
        return f"€{amount:,.2f}"
    else:
        return f"{currency} {amount:,.2f}"

def calculate_tax(income, brackets=None):
    """Menghitung pajak berdasarkan tax brackets"""
    if brackets is None:
        # Default Indonesian tax brackets (simplified)
        brackets = [
            (50000000, 0.05),    # 0-50 juta: 5%
            (250000000, 0.15),   # 50-250 juta: 15%
            (float('inf'), 0.25) # 250 juta+: 25%
        ]
    
    total_tax = 0
    remaining_income = income
    previous_bracket = 0
    
    for bracket_limit, tax_rate in brackets:
        if remaining_income <= 0:
            break
            
        taxable_in_bracket = min(remaining_income, bracket_limit - previous_bracket)
        total_tax += taxable_in_bracket * tax_rate
        remaining_income -= taxable_in_bracket
        previous_bracket = bracket_limit
        
        if bracket_limit == float('inf'):
            break
    
    return total_tax

# Test practical functions
print("Testing password_generator:")
print(f"  Basic password: {password_generator()}")
print(f"  Complex password: {password_generator(12, True, True)}")

print("\nTesting format_currency:")
print(f"  IDR: {format_currency(1000000)}")
print(f"  USD: {format_currency(1000, 'USD')}")
print(f"  EUR: {format_currency(1000, 'EUR')}")

print("\nTesting calculate_tax:")
print(f"  Tax for 30M: Rp{calculate_tax(30000000):,.0f}")
print(f"  Tax for 100M: Rp{calculate_tax(100000000):,.0f}")
print(f"  Tax for 500M: Rp{calculate_tax(500000000):,.0f}")

# SOLUSI 10: Function Documentation dan Testing
print("\nSOLUSI 10: Documentation & Testing")
print("-" * 34)

def calculate_bmi(weight, height):
    """
    Menghitung Body Mass Index (BMI).
    
    Args:
        weight (float): Berat badan dalam kilogram
        height (float): Tinggi badan dalam meter
    
    Returns:
        tuple: (BMI value, kategori BMI)
        
    Raises:
        ValueError: Jika weight atau height <= 0
        TypeError: Jika input bukan angka
        
    Example:
        >>> calculate_bmi(70, 1.75)
        (22.86, 'Normal')
    """
    # Validasi input
    if not isinstance(weight, (int, float)) or not isinstance(height, (int, float)):
        raise TypeError("Weight dan height harus berupa angka")
    
    if weight <= 0 or height <= 0:
        raise ValueError("Weight dan height harus lebih besar dari 0")
    
    # Hitung BMI
    bmi = weight / (height ** 2)
    
    # Tentukan kategori
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    
    return round(bmi, 2), category

def test_calculate_bmi():
    """Function untuk test calculate_bmi"""
    test_cases = [
        # (weight, height, expected_category)
        (70, 1.75, "Normal"),
        (50, 1.60, "Underweight"),
        (85, 1.70, "Overweight"),
        (100, 1.65, "Obese"),
        (65, 1.80, "Normal"),
    ]
    
    print("Running BMI tests:")
    passed = 0
    total = len(test_cases)
    
    for weight, height, expected in test_cases:
        try:
            bmi, category = calculate_bmi(weight, height)
            if category == expected:
                print(f"✅ Test passed: BMI({weight}, {height}) = {bmi} ({category})")
                passed += 1
            else:
                print(f"❌ Test failed: Expected {expected}, got {category}")
        except Exception as e:
            print(f"❌ Error in test: {e}")
    
    print(f"\nTest Results: {passed}/{total} passed")
    
    # Test error cases
    print("\nTesting error cases:")
    try:
        calculate_bmi(-10, 1.75)
    except ValueError as e:
        print(f"✅ Negative weight handled: {e}")
    
    try:
        calculate_bmi("70", 1.75)
    except TypeError as e:
        print(f"✅ String input handled: {e}")

# Run tests
test_calculate_bmi()

# BONUS: Advanced Function Techniques
print("\nBONUS: Advanced Techniques")
print("-" * 26)

# Decorator example
def timer_decorator(func):
    """Decorator untuk mengukur waktu eksekusi function"""
    import time
    
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"{func.__name__} executed in {end_time - start_time:.4f} seconds")
        return result
    
    return wrapper

@timer_decorator
def fibonacci_slow(n):
    """Fibonacci recursive (slow version)"""
    if n <= 1:
        return n
    return fibonacci_slow(n-1) + fibonacci_slow(n-2)

@timer_decorator
def fibonacci_fast(n):
    """Fibonacci iterative (fast version)"""
    if n <= 1:
        return n
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    
    return b

# Test decorators
print("Comparing Fibonacci implementations:")
print(f"Fibonacci(10) slow: {fibonacci_slow(10)}")
print(f"Fibonacci(10) fast: {fibonacci_fast(10)}")

print("\n" + "="*50)
print("🎉 SEMUA SOLUSI FUNCTIONS SELESAI!")
print("\n📚 KONSEP YANG DIPELAJARI:")
print("✅ Basic function definition dan calling")
print("✅ Parameters: positional, default, *args, **kwargs")
print("✅ Return values dan multiple returns")
print("✅ Variable scope: local vs global")
print("✅ Lambda functions dan functional programming")
print("✅ Recursion dan base cases")
print("✅ Higher-order functions")
print("✅ Error handling dalam functions")
print("✅ Function documentation dan testing")
print("✅ Practical applications")
print("✅ Advanced: decorators dan performance")
print("="*50)