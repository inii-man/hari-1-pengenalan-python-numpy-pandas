"""
Modul 5: Contoh Loops (Perulangan)
==================================

File ini berisi berbagai contoh penggunaan for loop dan while loop dalam Python.
"""

print("=== MODUL 5: LOOPS (PERULANGAN) ===\n")

# 1. FOR LOOP DASAR
print("1. FOR LOOP DASAR")
print("-" * 18)

# Loop dengan range
print("Angka 0-4:")
for i in range(5):
    print(i, end=" ")
print()

print("\nAngka 1-5:")
for i in range(1, 6):
    print(i, end=" ")
print()

print("\nAngka genap 0-10:")
for i in range(0, 11, 2):
    print(i, end=" ")
print()

print("\nCountdown 10-1:")
for i in range(10, 0, -1):
    print(i, end=" ")
print()

# 2. LOOP DENGAN COLLECTIONS
print("\n\n2. LOOP DENGAN COLLECTIONS")
print("-" * 28)

# Loop dengan list
buah = ["apel", "jeruk", "pisang", "mangga"]
print("Daftar buah:")
for item in buah:
    print(f"- {item}")

print("\nDaftar buah dengan nomor:")
for i, item in enumerate(buah, 1):
    print(f"{i}. {item}")

# Loop dengan string
kata = "Python"
print(f"\nHuruf dalam '{kata}':")
for huruf in kata:
    print(huruf, end=" ")
print()

# Loop dengan dictionary
mahasiswa = {
    "nama": "John",
    "umur": 20,
    "jurusan": "Informatika",
    "ipk": 3.75
}

print("\nData mahasiswa:")
for key, value in mahasiswa.items():
    print(f"{key.title()}: {value}")

# 3. WHILE LOOP
print("\n\n3. WHILE LOOP")
print("-" * 14)

# Countdown dengan while
print("Countdown while loop:")
count = 5
while count > 0:
    print(f"T-{count}")
    count -= 1
print("Blast off! 🚀")

# Akumulasi
print("\nMenjumlahkan 1+2+3+4+5:")
total = 0
i = 1
while i <= 5:
    total += i
    print(f"Step {i}: total = {total}")
    i += 1
print(f"Hasil akhir: {total}")

# 4. LOOP CONTROL STATEMENTS
print("\n\n4. LOOP CONTROL STATEMENTS")
print("-" * 27)

# Break example
print("Mencari angka 7 dalam list:")
angka = [1, 3, 5, 7, 9, 11, 13]
for num in angka:
    print(f"Memeriksa: {num}")
    if num == 7:
        print("✅ Angka 7 ditemukan!")
        break
else:
    print("❌ Angka 7 tidak ditemukan")

# Continue example
print("\nHanya mencetak angka ganjil:")
for i in range(1, 11):
    if i % 2 == 0:  # Skip angka genap
        continue
    print(f"Ganjil: {i}")

# While dengan break dan continue
print("\nInput processor (ketik 'quit' untuk keluar):")
commands = ["help", "status", "quit"]  # Simulasi input
for cmd in commands:
    print(f"Input: {cmd}")
    if cmd == "quit":
        print("Keluar dari program...")
        break
    elif cmd == "help":
        print("Bantuan: gunakan 'status' atau 'quit'")
    elif cmd == "status":
        print("Status: Program berjalan normal")
    else:
        print("Command tidak dikenal")

# 5. NESTED LOOPS
print("\n\n5. NESTED LOOPS")
print("-" * 16)

# Tabel perkalian
print("Tabel perkalian 1-5:")
for i in range(1, 6):
    for j in range(1, 6):
        hasil = i * j
        print(f"{hasil:2d}", end=" ")
    print()  # New line

# Pola bintang
print("\nPola segitiga bintang:")
for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()

# Pola angka
print("\nPola segitiga angka:")
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# Matrix
print("\nMatrix 3x3:")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for baris in matrix:
    for elemen in baris:
        print(f"{elemen:2d}", end=" ")
    print()

# 6. ADVANCED PATTERNS
print("\n\n6. ADVANCED PATTERNS")
print("-" * 20)

# Piramida bintang
print("Piramida bintang:")
for i in range(1, 6):
    # Spasi untuk center
    for j in range(6 - i):
        print(" ", end="")
    # Bintang
    for k in range(2 * i - 1):
        print("*", end="")
    print()

# Diamond pattern
print("\nDiamond pattern:")
# Bagian atas
for i in range(1, 5):
    for j in range(5 - i):
        print(" ", end="")
    for k in range(2 * i - 1):
        print("*", end="")
    print()
# Bagian bawah
for i in range(3, 0, -1):
    for j in range(5 - i):
        print(" ", end="")
    for k in range(2 * i - 1):
        print("*", end="")
    print()

# 7. LIST COMPREHENSION
print("\n\n7. LIST COMPREHENSION")
print("-" * 21)

# Squares
squares = [i ** 2 for i in range(1, 6)]
print(f"Squares 1-5: {squares}")

# Even numbers
evens = [i for i in range(1, 21) if i % 2 == 0]
print(f"Even numbers 1-20: {evens}")

# String lengths
words = ["python", "java", "javascript", "go", "rust"]
lengths = [len(word) for word in words]
print(f"Word lengths: {lengths}")

# Nested list comprehension
multiplication_table = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(f"Multiplication table: {multiplication_table}")

# 8. PRACTICAL EXAMPLES
print("\n\n8. PRACTICAL EXAMPLES")
print("-" * 22)

# Faktorial
def hitung_faktorial(n):
    hasil = 1
    print(f"Menghitung {n}!:")
    for i in range(1, n + 1):
        hasil *= i
        print(f"{i}! = {hasil}")
    return hasil

faktorial_5 = hitung_faktorial(5)
print(f"5! = {faktorial_5}")

# Fibonacci sequence
print("\nDeret Fibonacci 10 angka pertama:")
a, b = 0, 1
fibonacci = [a, b]
for i in range(8):  # 10 - 2 (sudah ada a dan b)
    next_num = a + b
    fibonacci.append(next_num)
    a, b = b, next_num

print(fibonacci)

# Prime numbers
print("\nBilangan prima 1-20:")
primes = []
for num in range(2, 21):
    is_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(num)

print(primes)

# 9. GAME EXAMPLE - Number Guessing
print("\n\n9. GAME EXAMPLE")
print("-" * 16)

import random

secret_number = random.randint(1, 10)
max_attempts = 3
guesses = [5, 3, 7]  # Simulasi input user

print("🎮 Game Tebak Angka (1-10)!")
print(f"Anda punya {max_attempts} kesempatan")

for attempt in range(max_attempts):
    guess = guesses[attempt] if attempt < len(guesses) else secret_number
    print(f"\nAttempt {attempt + 1}: Tebakan = {guess}")
    
    if guess == secret_number:
        print(f"🎉 Benar! Angka yang benar adalah {secret_number}")
        break
    elif guess < secret_number:
        print("📈 Terlalu kecil!")
    else:
        print("📉 Terlalu besar!")
    
    if attempt == max_attempts - 1:
        print(f"😞 Game over! Angka yang benar adalah {secret_number}")

# 10. PERFORMANCE COMPARISON
print("\n\n10. PERFORMANCE TIPS")
print("-" * 20)

# Efficient range usage
print("Range adalah memory efficient:")
print("range(1000000) tidak membuat list di memory")
print(f"Hanya menggunakan {range(1000000).__sizeof__()} bytes")

# List vs generator
print("\nList comprehension vs generator:")
list_comp = [i ** 2 for i in range(1000)]
gen_comp = (i ** 2 for i in range(1000))
print(f"List comprehension: {list_comp.__sizeof__()} bytes")
print(f"Generator: {gen_comp.__sizeof__()} bytes")

print("\n" + "="*50)
print("✅ Contoh loops selesai!")
print("Lanjutkan ke exercises.py untuk latihan.")
print("="*50)