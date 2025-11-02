"""
Modul 3: Solusi Latihan Operators
=================================

Berikut adalah solusi untuk latihan-latihan di exercises.py
"""

print("=== SOLUSI LATIHAN OPERATORS ===\n")

# SOLUSI LATIHAN 1: Arithmetic Operators
print("=== SOLUSI LATIHAN 1: ARITHMETIC OPERATORS ===")

a = 25
b = 7

print(f"a = {a}, b = {b}")
print(f"1. Penjumlahan: {a} + {b} = {a + b}")
print(f"2. Pengurangan: {a} - {b} = {a - b}")
print(f"3. Perkalian: {a} * {b} = {a * b}")
print(f"4. Pembagian: {a} / {b} = {a / b}")
print(f"5. Floor division: {a} // {b} = {a // b}")
print(f"6. Modulus: {a} % {b} = {a % b}")
print(f"7. Pangkat: {a} ** {b} = {a ** b}")

# SOLUSI LATIHAN 2: Comparison Operators
print("\n\n=== SOLUSI LATIHAN 2: COMPARISON OPERATORS ===")

print(f"1. 15 == 15.0: {15 == 15.0}")  # True
print(f"2. 10 != '10': {10 != '10'}")  # True  
print(f"3. 25 > 20: {25 > 20}")        # True
print(f"4. 30 <= 30: {30 <= 30}")      # True
print(f"5. 5 < 8 < 10: {5 < 8 < 10}")  # True

# SOLUSI LATIHAN 3: Logical Operators
print("\n\n=== SOLUSI LATIHAN 3: LOGICAL OPERATORS ===")

calon1 = {"umur": 18, "nilai": 85, "kurang_mampu": False}
calon2 = {"umur": 16, "nilai": 95, "kurang_mampu": True}
calon3 = {"umur": 19, "nilai": 75, "kurang_mampu": True}

def evaluasi_calon(data):
    umur = data["umur"]
    nilai = data["nilai"]
    kurang_mampu = data["kurang_mampu"]
    
    # Syarat diterima
    diterima = umur >= 17 and nilai >= 80
    
    # Syarat beasiswa
    beasiswa = nilai >= 90 or kurang_mampu
    
    return diterima, beasiswa

print("Evaluasi penerimaan mahasiswa:")

for i, calon in enumerate([calon1, calon2, calon3], 1):
    diterima, beasiswa = evaluasi_calon(calon)
    print(f"Calon {i}: umur={calon['umur']}, nilai={calon['nilai']}, kurang_mampu={calon['kurang_mampu']}")
    print(f"  Diterima: {diterima}")
    print(f"  Beasiswa: {beasiswa if diterima else 'N/A (tidak diterima)'}")

# SOLUSI LATIHAN 4: Assignment Operators
print("\n\n=== SOLUSI LATIHAN 4: ASSIGNMENT OPERATORS ===")

x = 100
print(f"Nilai awal: x = {x}")

x += 50  # Tambah 50
print(f"Setelah += 50: x = {x}")

x -= 25  # Kurang 25
print(f"Setelah -= 25: x = {x}")

x *= 2   # Kali 2
print(f"Setelah *= 2: x = {x}")

x /= 5   # Bagi 5
print(f"Setelah /= 5: x = {x}")

x //= 3  # Floor division dengan 3
print(f"Setelah //= 3: x = {x}")

x %= 7   # Modulus dengan 7
print(f"Setelah %= 7: x = {x}")

x **= 2  # Pangkat 2
print(f"Setelah **= 2: x = {x}")

# SOLUSI LATIHAN 5: Operator Precedence
print("\n\n=== SOLUSI LATIHAN 5: OPERATOR PRECEDENCE ===")

expressions = [
    "2 + 3 * 4",
    "(2 + 3) * 4", 
    "10 - 6 / 2",
    "(10 - 6) / 2",
    "2 ** 3 * 4",
    "2 ** (3 * 4)",
    "15 % 4 + 2 * 3",
    "(15 % 4 + 2) * 3"
]

print("Prediksi vs Hasil Python:")
for expr in expressions:
    hasil = eval(expr)
    print(f"{expr} = {hasil}")

# SOLUSI LATIHAN 6: String Comparison
print("\n\n=== SOLUSI LATIHAN 6: STRING COMPARISON ===")

print(f"1. 'apple' < 'banana': {'apple' < 'banana'}")  # True (alphabetical)
print(f"2. 'Python' == 'python': {'Python' == 'python'}")  # False (case sensitive)
print(f"3. '123' == 123: {'123' == 123}")  # False (different types)
print(f"4. 'an' in 'banana': {'an' in 'banana'}")  # True
print(f"5. 'Python' not in 'Java Programming': {'Python' not in 'Java Programming'}")  # True

# SOLUSI LATIHAN 7: Sistem Grading
print("\n\n=== SOLUSI LATIHAN 7: SISTEM GRADING ===")

def tentukan_grade(nilai, kehadiran):
    if nilai >= 90 and kehadiran >= 80:
        return "A"
    elif nilai >= 80 and kehadiran >= 75:
        return "B"
    elif nilai >= 70 and kehadiran >= 70:
        return "C"
    elif nilai >= 60 and kehadiran >= 65:
        return "D"
    else:
        return "F"

siswa_data = [
    {"nama": "Alice", "nilai": 92, "kehadiran": 85},
    {"nama": "Bob", "nilai": 88, "kehadiran": 70},
    {"nama": "Charlie", "nilai": 75, "kehadiran": 80},
    {"nama": "Diana", "nilai": 65, "kehadiran": 60}
]

print("Sistem Grading:")
for siswa in siswa_data:
    grade = tentukan_grade(siswa["nilai"], siswa["kehadiran"])
    print(f"{siswa['nama']}: Nilai={siswa['nilai']}, Kehadiran={siswa['kehadiran']}% -> Grade {grade}")

# SOLUSI LATIHAN 8: Boolean Logic Challenge
print("\n\n=== SOLUSI LATIHAN 8: BOOLEAN LOGIC CHALLENGE ===")

expressions = [
    "True and False or True",
    "not False and True or False", 
    "(True or False) and not (True and False)",
    "not (not True or False) and True"
]

print("Boolean Logic Challenge:")
for expr in expressions:
    hasil = eval(expr)
    print(f"{expr} = {hasil}")

# Penjelasan:
print("\nPenjelasan:")
print("1. True and False or True = False or True = True")
print("2. not False and True or False = True and True or False = True or False = True")
print("3. (True or False) and not (True and False) = True and not False = True and True = True")
print("4. not (not True or False) and True = not (False or False) and True = not False and True = True and True = True")

# SOLUSI LATIHAN 9: Membership dan Identity
print("\n\n=== SOLUSI LATIHAN 9: MEMBERSHIP DAN IDENTITY ===")

print(f"1. 'e' in 'Hello': {'e' in 'Hello'}")  # True
print(f"2. 5 in [1,2,3,4,5]: {5 in [1, 2, 3, 4, 5]}")  # True
print(f"3. 'Python' not in 'Java Programming': {'Python' not in 'Java Programming'}")  # True

# Identity test
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(f"4. list1 = {list1}, list2 = {list2}")
print(f"   list1 == list2: {list1 == list2}")  # True (same values)
print(f"   list1 is list2: {list1 is list2}")  # False (different objects)

print(f"5. list3 = list1")
print(f"   list1 == list3: {list1 == list3}")  # True (same values)
print(f"   list1 is list3: {list1 is list3}")  # True (same object)

# SOLUSI LATIHAN 10: Kalkulator Sederhana
print("\n\n=== SOLUSI LATIHAN 10: KALKULATOR SEDERHANA ===")

def kalkulator(angka1, operator, angka2):
    try:
        if operator == "+":
            return angka1 + angka2
        elif operator == "-":
            return angka1 - angka2
        elif operator == "*":
            return angka1 * angka2
        elif operator == "/":
            if angka2 == 0:
                return "Error: Pembagian dengan nol!"
            return angka1 / angka2
        elif operator == "//":
            if angka2 == 0:
                return "Error: Pembagian dengan nol!"
            return angka1 // angka2
        elif operator == "%":
            if angka2 == 0:
                return "Error: Pembagian dengan nol!"
            return angka1 % angka2
        elif operator == "**":
            return angka1 ** angka2
        else:
            return "Error: Operator tidak valid!"
    except Exception as e:
        return f"Error: {e}"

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
for angka1, op, angka2 in test_cases:
    hasil = kalkulator(angka1, op, angka2)
    print(f"{angka1} {op} {angka2} = {hasil}")

print("\n" + "="*50)
print("🎉 Selamat! Anda telah menyelesaikan Modul 3!")
print("Lanjutkan ke Modul 4 untuk mempelajari Control Structures.")
print("="*50)