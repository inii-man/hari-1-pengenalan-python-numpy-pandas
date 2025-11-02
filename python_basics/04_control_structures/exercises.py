"""
Modul 4: Latihan Control Structures  
===================================

Kerjakan latihan-latihan berikut untuk menguji pemahaman Anda tentang control structures.
"""

print("=== LATIHAN CONTROL STRUCTURES ===\n")

# LATIHAN 1: Basic If Statements
print("=== LATIHAN 1: BASIC IF STATEMENTS ===")
"""
Buat program yang:
1. Cek apakah angka 25 adalah bilangan positif
2. Cek apakah string "Python" memiliki lebih dari 5 karakter
3. Cek apakah 100 habis dibagi 10
4. Cek apakah tahun 2024 adalah tahun kabisat (habis dibagi 4)
"""

# Tulis kode Anda di sini:




# LATIHAN 2: If-Else Statements
print("\n\n=== LATIHAN 2: IF-ELSE STATEMENTS ===")
"""
Buat program untuk:
1. Menentukan apakah angka 17 genap atau ganjil
2. Mengecek apakah seseorang dengan umur 16 boleh mengemudi (minimal 17)
3. Menentukan apakah nilai 75 lulus (minimal 70) atau tidak
4. Mengecek apakah password "abc123" aman (minimal 8 karakter)
"""

# Tulis kode Anda di sini:




# LATIHAN 3: If-Elif-Else Chain
print("\n\n=== LATIHAN 3: IF-ELIF-ELSE CHAIN ===")
"""
Buat sistem kategori BMI:
- BMI < 18.5: Underweight
- 18.5 <= BMI < 25: Normal weight  
- 25 <= BMI < 30: Overweight
- BMI >= 30: Obese

Test dengan:
- Tinggi: 170 cm, Berat: 60 kg
- Tinggi: 175 cm, Berat: 80 kg
- Tinggi: 160 cm, Berat: 90 kg

Formula BMI: berat / (tinggi_meter^2)
"""

# Data test
data_bmi = [
    (170, 60),  # tinggi (cm), berat (kg)
    (175, 80),
    (160, 90)
]

# Tulis kode untuk menghitung dan kategorikan BMI:




# LATIHAN 4: Logical Operators
print("\n\n=== LATIHAN 4: LOGICAL OPERATORS ===")
"""
Buat sistem validasi pendaftaran dengan syarat:
- Umur: 18-65 tahun
- Pendidikan: minimal SMA
- Status: belum menikah ATAU tidak punya tanggungan
- Pengalaman: minimal 1 tahun ATAU fresh graduate dengan IPK >= 3.5

Test dengan kandidat:
1. Umur: 25, Pendidikan: "S1", Menikah: False, Tanggungan: 0, Pengalaman: 2, IPK: 3.2
2. Umur: 22, Pendidikan: "SMA", Menikah: True, Tanggungan: 1, Pengalaman: 0, IPK: 3.7
3. Umur: 17, Pendidikan: "S1", Menikah: False, Tanggungan: 0, Pengalaman: 1, IPK: 3.8
"""

kandidat_data = [
    {"nama": "Alice", "umur": 25, "pendidikan": "S1", "menikah": False, "tanggungan": 0, "pengalaman": 2, "ipk": 3.2},
    {"nama": "Bob", "umur": 22, "pendidikan": "SMA", "menikah": True, "tanggungan": 1, "pengalaman": 0, "ipk": 3.7},
    {"nama": "Charlie", "umur": 17, "pendidikan": "S1", "menikah": False, "tanggungan": 0, "pengalaman": 1, "ipk": 3.8}
]

# Tulis kode untuk evaluasi setiap kandidat:




# LATIHAN 5: Nested Conditions
print("\n\n=== LATIHAN 5: NESTED CONDITIONS ===")
"""
Buat sistem rekomendasi aktivitas berdasarkan:
- Cuaca: "cerah", "berawan", "hujan"
- Suhu: 0-50°C
- Hari: "weekday" atau "weekend"

Logika:
- Jika cerah:
  - Suhu 20-30°C: aktivitas outdoor
  - Suhu < 20°C atau > 30°C: aktivitas indoor
- Jika berawan:
  - Weekend: aktivitas ringan outdoor
  - Weekday: aktivitas indoor
- Jika hujan: selalu aktivitas indoor

Test dengan:
1. Cerah, 25°C, weekend
2. Berawan, 18°C, weekday  
3. Hujan, 22°C, weekend
4. Cerah, 35°C, weekday
"""

kondisi_test = [
    ("cerah", 25, "weekend"),
    ("berawan", 18, "weekday"),
    ("hujan", 22, "weekend"),
    ("cerah", 35, "weekday")
]

# Tulis kode untuk rekomendasi aktivitas:




# LATIHAN 6: Comparison Chaining
print("\n\n=== LATIHAN 6: COMPARISON CHAINING ===")
"""
Gunakan comparison chaining untuk:
1. Cek apakah nilai 85 dalam rentang passing grade (70-100)
2. Cek apakah karakter 'm' berada di antara 'a' dan 'z' secara alfabetis
3. Cek apakah umur 25 dalam kategori dewasa muda (18-30)
4. Validasi input angka apakah dalam rentang 1-10
5. Cek apakah IPK 3.75 dalam kategori cum laude (3.5-4.0)
"""

# Test data
test_data = [
    ("Nilai", 85, 70, 100),
    ("Karakter", 'm', 'a', 'z'),  
    ("Umur", 25, 18, 30),
    ("Input", 7, 1, 10),
    ("IPK", 3.75, 3.5, 4.0)
]

# Tulis kode dengan comparison chaining:




# LATIHAN 7: Ternary Operator
print("\n\n=== LATIHAN 7: TERNARY OPERATOR ===")
"""
Konversi if-else berikut menjadi ternary operator:

1. if temperature > 30:
       status = "hot"
   else:
       status = "cool"

2. if score >= 80:
       grade = "A"
   else:
       grade = "B" if score >= 70 else "C"

3. if age >= 18:
       ticket_price = 50000
   else:
       ticket_price = 25000

4. if is_member:
       discount = 0.2
   else:
       discount = 0.1 if purchase > 100000 else 0
"""

# Test data
temperature = 35
score = 75
age = 16
is_member = True
purchase = 150000

# Tulis ternary operators:




# LATIHAN 8: Membership Operators
print("\n\n=== LATIHAN 8: MEMBERSHIP OPERATORS ===")
"""
Buat sistem validasi dengan membership operators:
1. Cek apakah username hanya berisi karakter yang diizinkan (a-z, 0-9, _)
2. Cek apakah file extension termasuk dalam format yang didukung
3. Cek apakah kode negara ada dalam daftar negara ASEAN
4. Validasi apakah semua karakter dalam password adalah karakter kuat
"""

# Data untuk testing
username = "user_123"
allowed_chars = "abcdefghijklmnopqrstuvwxyz0123456789_"

filename = "document.pdf"
supported_formats = [".pdf", ".doc", ".docx", ".txt"]

country_code = "ID"
asean_countries = ["ID", "MY", "SG", "TH", "PH", "VN", "MM", "KH", "LA", "BN"]

password = "Pass123!"
strong_chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"

# Tulis kode validasi:




# LATIHAN 9: Complex Decision Tree
print("\n\n=== LATIHAN 9: COMPLEX DECISION TREE ===")
"""
Buat sistem kredit scoring yang menentukan apakah loan disetujui:

Kriteria:
1. Credit score >= 700: Pre-approved
2. Credit score 600-699:
   - Income >= 5000000 DAN debt_ratio < 30%: Approved
   - Income >= 3000000 DAN debt_ratio < 20%: Approved  
   - Lainnya: Review manual
3. Credit score < 600: Rejected

Test dengan:
- Customer 1: Credit=750, Income=6000000, Debt_ratio=25%
- Customer 2: Credit=650, Income=4000000, Debt_ratio=35%
- Customer 3: Credit=620, Income=5500000, Debt_ratio=18%
- Customer 4: Credit=580, Income=7000000, Debt_ratio=15%
"""

customers = [
    {"nama": "Customer 1", "credit_score": 750, "income": 6000000, "debt_ratio": 25},
    {"nama": "Customer 2", "credit_score": 650, "income": 4000000, "debt_ratio": 35},
    {"nama": "Customer 3", "credit_score": 620, "income": 5500000, "debt_ratio": 18},
    {"nama": "Customer 4", "credit_score": 580, "income": 7000000, "debt_ratio": 15}
]

# Tulis kode credit scoring:




# LATIHAN 10: Game Logic - Rock Paper Scissors
print("\n\n=== LATIHAN 10: ROCK PAPER SCISSORS GAME ===")
"""
Buat logika permainan Rock Paper Scissors:
- Rock beats Scissors
- Scissors beats Paper  
- Paper beats Rock
- Same choice = Tie

Input: player1_choice, player2_choice
Output: "Player 1 wins", "Player 2 wins", atau "Tie"

Test semua kombinasi:
- Rock vs Rock, Rock vs Paper, Rock vs Scissors
- Paper vs Rock, Paper vs Paper, Paper vs Scissors  
- Scissors vs Rock, Scissors vs Paper, Scissors vs Scissors
"""

# Test cases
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
    # Tulis logika game di sini:
    pass

# Test semua games:
print("Rock Paper Scissors Results:")
for p1, p2 in test_games:
    result = rock_paper_scissors(p1, p2)
    print(f"{p1} vs {p2}: {result}")

print("\n" + "="*50)
print("Selesaikan semua latihan, lalu cek solutions.py")
print("="*50)