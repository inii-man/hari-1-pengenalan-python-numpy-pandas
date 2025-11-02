"""
Modul 4: Solusi Latihan Control Structures
==========================================

Berikut adalah solusi untuk latihan-latihan di exercises.py
"""

print("=== SOLUSI LATIHAN CONTROL STRUCTURES ===\n")

# SOLUSI LATIHAN 1: Basic If Statements
print("=== SOLUSI LATIHAN 1: BASIC IF STATEMENTS ===")

# 1. Cek bilangan positif
angka = 25
if angka > 0:
    print(f"1. {angka} adalah bilangan positif")

# 2. Cek panjang string
string_test = "Python"
if len(string_test) > 5:
    print(f"2. '{string_test}' memiliki lebih dari 5 karakter ({len(string_test)} karakter)")

# 3. Cek habis dibagi 10
angka_test = 100
if angka_test % 10 == 0:
    print(f"3. {angka_test} habis dibagi 10")

# 4. Cek tahun kabisat
tahun = 2024
if tahun % 4 == 0:
    print(f"4. {tahun} adalah tahun kabisat")

# SOLUSI LATIHAN 2: If-Else Statements
print("\n\n=== SOLUSI LATIHAN 2: IF-ELSE STATEMENTS ===")

# 1. Genap atau ganjil
angka_genap = 17
if angka_genap % 2 == 0:
    print(f"1. {angka_genap} adalah bilangan genap")
else:
    print(f"1. {angka_genap} adalah bilangan ganjil")

# 2. Boleh mengemudi
umur_mengemudi = 16
if umur_mengemudi >= 17:
    print(f"2. Umur {umur_mengemudi}: Boleh mengemudi")
else:
    print(f"2. Umur {umur_mengemudi}: Belum boleh mengemudi")

# 3. Lulus atau tidak
nilai_lulus = 75
if nilai_lulus >= 70:
    print(f"3. Nilai {nilai_lulus}: Lulus")
else:
    print(f"3. Nilai {nilai_lulus}: Tidak lulus")

# 4. Password aman
password_test = "abc123"
if len(password_test) >= 8:
    print(f"4. Password '{password_test}': Aman")
else:
    print(f"4. Password '{password_test}': Tidak aman (kurang dari 8 karakter)")

# SOLUSI LATIHAN 3: If-Elif-Else Chain (BMI)
print("\n\n=== SOLUSI LATIHAN 3: IF-ELIF-ELSE CHAIN (BMI) ===")

data_bmi = [
    (170, 60),
    (175, 80),
    (160, 90)
]

def kategorikan_bmi(tinggi_cm, berat_kg):
    tinggi_m = tinggi_cm / 100
    bmi = berat_kg / (tinggi_m ** 2)
    
    if bmi < 18.5:
        kategori = "Underweight"
    elif bmi < 25:
        kategori = "Normal weight"
    elif bmi < 30:
        kategori = "Overweight"
    else:
        kategori = "Obese"
    
    return bmi, kategori

for i, (tinggi, berat) in enumerate(data_bmi, 1):
    bmi, kategori = kategorikan_bmi(tinggi, berat)
    print(f"Test {i}: Tinggi={tinggi}cm, Berat={berat}kg -> BMI={bmi:.1f} ({kategori})")

# SOLUSI LATIHAN 4: Logical Operators
print("\n\n=== SOLUSI LATIHAN 4: LOGICAL OPERATORS ===")

kandidat_data = [
    {"nama": "Alice", "umur": 25, "pendidikan": "S1", "menikah": False, "tanggungan": 0, "pengalaman": 2, "ipk": 3.2},
    {"nama": "Bob", "umur": 22, "pendidikan": "SMA", "menikah": True, "tanggungan": 1, "pengalaman": 0, "ipk": 3.7},
    {"nama": "Charlie", "umur": 17, "pendidikan": "S1", "menikah": False, "tanggungan": 0, "pengalaman": 1, "ipk": 3.8}
]

def evaluasi_kandidat(kandidat):
    # Syarat umur
    umur_valid = 18 <= kandidat["umur"] <= 65
    
    # Syarat pendidikan
    pendidikan_valid = kandidat["pendidikan"] in ["SMA", "S1", "S2", "S3"]
    
    # Syarat status (belum menikah ATAU tidak punya tanggungan)
    status_valid = not kandidat["menikah"] or kandidat["tanggungan"] == 0
    
    # Syarat pengalaman (minimal 1 tahun ATAU fresh graduate dengan IPK >= 3.5)
    pengalaman_valid = kandidat["pengalaman"] >= 1 or (kandidat["pengalaman"] == 0 and kandidat["ipk"] >= 3.5)
    
    # Semua syarat harus terpenuhi
    diterima = umur_valid and pendidikan_valid and status_valid and pengalaman_valid
    
    return {
        "umur_valid": umur_valid,
        "pendidikan_valid": pendidikan_valid,
        "status_valid": status_valid,
        "pengalaman_valid": pengalaman_valid,
        "diterima": diterima
    }

for kandidat in kandidat_data:
    hasil = evaluasi_kandidat(kandidat)
    print(f"{kandidat['nama']}: {'✅ DITERIMA' if hasil['diterima'] else '❌ DITOLAK'}")
    if not hasil['diterima']:
        alasan = []
        if not hasil['umur_valid']:
            alasan.append("umur tidak valid")
        if not hasil['pendidikan_valid']:
            alasan.append("pendidikan tidak mencukupi")
        if not hasil['status_valid']:
            alasan.append("status tidak memenuhi")
        if not hasil['pengalaman_valid']:
            alasan.append("pengalaman tidak mencukupi")
        print(f"  Alasan: {', '.join(alasan)}")

# SOLUSI LATIHAN 5: Nested Conditions
print("\n\n=== SOLUSI LATIHAN 5: NESTED CONDITIONS ===")

kondisi_test = [
    ("cerah", 25, "weekend"),
    ("berawan", 18, "weekday"),
    ("hujan", 22, "weekend"),
    ("cerah", 35, "weekday")
]

def rekomendasi_aktivitas(cuaca, suhu, hari):
    if cuaca == "cerah":
        if 20 <= suhu <= 30:
            return "🌞 Aktivitas outdoor - cuaca sempurna!"
        else:
            return "🏠 Aktivitas indoor - cerah tapi suhu kurang nyaman"
    elif cuaca == "berawan":
        if hari == "weekend":
            return "🚶 Aktivitas ringan outdoor - weekend santai"
        else:
            return "🏢 Aktivitas indoor - hari kerja"
    elif cuaca == "hujan":
        return "☔ Aktivitas indoor - hujan"
    else:
        return "❓ Cuaca tidak dikenali"

for i, (cuaca, suhu, hari) in enumerate(kondisi_test, 1):
    rekomendasi = rekomendasi_aktivitas(cuaca, suhu, hari)
    print(f"Test {i}: {cuaca}, {suhu}°C, {hari} -> {rekomendasi}")

# SOLUSI LATIHAN 6: Comparison Chaining
print("\n\n=== SOLUSI LATIHAN 6: COMPARISON CHAINING ===")

test_data = [
    ("Nilai", 85, 70, 100),
    ("Karakter", 'm', 'a', 'z'),  
    ("Umur", 25, 18, 30),
    ("Input", 7, 1, 10),
    ("IPK", 3.75, 3.5, 4.0)
]

for label, value, min_val, max_val in test_data:
    if min_val <= value <= max_val:
        print(f"✅ {label} {value} dalam rentang {min_val}-{max_val}")
    else:
        print(f"❌ {label} {value} di luar rentang {min_val}-{max_val}")

# SOLUSI LATIHAN 7: Ternary Operator
print("\n\n=== SOLUSI LATIHAN 7: TERNARY OPERATOR ===")

temperature = 35
score = 75
age = 16
is_member = True
purchase = 150000

# 1. Temperature status
status = "hot" if temperature > 30 else "cool"
print(f"1. Temperature {temperature}°C: {status}")

# 2. Grade dengan nested ternary
grade = "A" if score >= 80 else ("B" if score >= 70 else "C")
print(f"2. Score {score}: Grade {grade}")

# 3. Ticket price
ticket_price = 50000 if age >= 18 else 25000
print(f"3. Age {age}: Ticket price Rp{ticket_price:,}")

# 4. Discount
discount = 0.2 if is_member else (0.1 if purchase > 100000 else 0)
print(f"4. Member: {is_member}, Purchase: Rp{purchase:,} -> Discount: {discount*100}%")

# SOLUSI LATIHAN 8: Membership Operators
print("\n\n=== SOLUSI LATIHAN 8: MEMBERSHIP OPERATORS ===")

username = "user_123"
allowed_chars = "abcdefghijklmnopqrstuvwxyz0123456789_"

filename = "document.pdf"
supported_formats = [".pdf", ".doc", ".docx", ".txt"]

country_code = "ID"
asean_countries = ["ID", "MY", "SG", "TH", "PH", "VN", "MM", "KH", "LA", "BN"]

password = "Pass123!"
strong_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"

# 1. Username validation
username_valid = all(char in allowed_chars for char in username)
print(f"1. Username '{username}': {'✅ Valid' if username_valid else '❌ Invalid'}")

# 2. File format validation
file_extension = "." + filename.split(".")[-1] if "." in filename else ""
format_supported = file_extension in supported_formats
print(f"2. File '{filename}': {'✅ Supported' if format_supported else '❌ Not supported'}")

# 3. Country code validation
country_valid = country_code in asean_countries
print(f"3. Country '{country_code}': {'✅ ASEAN member' if country_valid else '❌ Not ASEAN'}")

# 4. Password strength
password_strong = all(char in strong_chars for char in password)
print(f"4. Password: {'✅ Strong characters' if password_strong else '❌ Contains weak characters'}")

# SOLUSI LATIHAN 9: Complex Decision Tree (Credit Scoring)
print("\n\n=== SOLUSI LATIHAN 9: COMPLEX DECISION TREE ===")

customers = [
    {"nama": "Customer 1", "credit_score": 750, "income": 6000000, "debt_ratio": 25},
    {"nama": "Customer 2", "credit_score": 650, "income": 4000000, "debt_ratio": 35},
    {"nama": "Customer 3", "credit_score": 620, "income": 5500000, "debt_ratio": 18},
    {"nama": "Customer 4", "credit_score": 580, "income": 7000000, "debt_ratio": 15}
]

def credit_decision(credit_score, income, debt_ratio):
    if credit_score >= 700:
        return "✅ PRE-APPROVED"
    elif credit_score >= 600:
        if (income >= 5000000 and debt_ratio < 30) or (income >= 3000000 and debt_ratio < 20):
            return "✅ APPROVED"
        else:
            return "⏳ REVIEW MANUAL"
    else:
        return "❌ REJECTED"

for customer in customers:
    decision = credit_decision(customer["credit_score"], customer["income"], customer["debt_ratio"])
    print(f"{customer['nama']}: Credit={customer['credit_score']}, Income=Rp{customer['income']:,}, Debt={customer['debt_ratio']}% -> {decision}")

# SOLUSI LATIHAN 10: Rock Paper Scissors Game
print("\n\n=== SOLUSI LATIHAN 10: ROCK PAPER SCISSORS GAME ===")

test_games = [
    ("Rock", "Rock"),
    ("Rock", "Paper"), 
    ("Rock", "Scissors"),
    ("Paper", "Rock"),
    ("Paper", "Paper"),
    ("Paper", "Scissors"),
    ("Scissors", "Rock"),
    ("Scissors", "Paper"),
    ("Scissors", "Scissors")
]

def rock_paper_scissors(player1, player2):
    if player1 == player2:
        return "🤝 Tie"
    elif (player1 == "Rock" and player2 == "Scissors") or \
         (player1 == "Scissors" and player2 == "Paper") or \
         (player1 == "Paper" and player2 == "Rock"):
        return "🏆 Player 1 wins"
    else:
        return "🏆 Player 2 wins"

print("Rock Paper Scissors Results:")
for p1, p2 in test_games:
    result = rock_paper_scissors(p1, p2)
    print(f"{p1:8} vs {p2:8}: {result}")

print("\n" + "="*50)
print("🎉 Selamat! Anda telah menyelesaikan Modul 4!")
print("Lanjutkan ke Modul 5 untuk mempelajari Loops.")
print("="*50)