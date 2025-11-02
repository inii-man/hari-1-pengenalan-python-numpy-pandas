"""
Modul 5: Solusi Latihan Loops (Perulangan)
==========================================

Berikut adalah solusi untuk latihan-latihan di exercises.py
"""

print("=== SOLUSI LATIHAN LOOPS (PERULANGAN) ===\n")

# SOLUSI LATIHAN 1: For Loop Dasar
print("=== SOLUSI LATIHAN 1: FOR LOOP DASAR ===")

print("1. Angka 1-10:")
for i in range(1, 11):
    print(i, end=" ")
print()

print("\n2. Angka genap 2-20:")
for i in range(2, 21, 2):
    print(i, end=" ")
print()

print("\n3. Angka 50-40 (mundur):")
for i in range(50, 39, -1):
    print(i, end=" ")
print()

print("\n4. Tabel perkalian 7:")
for i in range(1, 11):
    hasil = 7 * i
    print(f"7 x {i} = {hasil}")

# SOLUSI LATIHAN 2: Loop dengan Collections
print("\n\n=== SOLUSI LATIHAN 2: LOOP DENGAN COLLECTIONS ===")

nama_siswa = ["Alice", "Bob", "Charlie", "Diana", "Eva"]
nilai_siswa = [85, 92, 78, 96, 88]

print("1. Daftar siswa:")
for i, nama in enumerate(nama_siswa, 1):
    print(f"{i}. {nama}")

print("\n2. Nama dan nilai siswa:")
for nama, nilai in zip(nama_siswa, nilai_siswa):
    print(f"{nama}: {nilai}")

print("\n3. Rata-rata nilai:")
total = sum(nilai_siswa)
rata_rata = total / len(nilai_siswa)
print(f"Total: {total}")
print(f"Rata-rata: {rata_rata:.2f}")

print("\n4. Siswa dengan nilai tertinggi:")
nilai_tertinggi = max(nilai_siswa)
index_tertinggi = nilai_siswa.index(nilai_tertinggi)
siswa_terbaik = nama_siswa[index_tertinggi]
print(f"{siswa_terbaik} dengan nilai {nilai_tertinggi}")

# SOLUSI LATIHAN 3: While Loop
print("\n\n=== SOLUSI LATIHAN 3: WHILE LOOP ===")

print("1. Countdown New Year:")
count = 10
while count > 0:
    print(f"{count}...")
    count -= 1
print("🎉 Happy New Year!")

print("\n2. Menghitung digit dalam 12345:")
number = 12345
digit_count = 0
temp = number
while temp > 0:
    digit_count += 1
    temp //= 10
print(f"Angka {number} memiliki {digit_count} digit")

print("\n3. Input processor (simulasi):")
inputs = ["hello", "world", "python", "stop"]
i = 0
while i < len(inputs):
    user_input = inputs[i]
    print(f"Input: {user_input}")
    if user_input == "stop":
        print("Program dihentikan")
        break
    print(f"Memproses: {user_input}")
    i += 1

# SOLUSI LATIHAN 4: Loop Control
print("\n\n=== SOLUSI LATIHAN 4: LOOP CONTROL ===")

print("1. Angka habis dibagi 3, stop di 15:")
for i in range(1, 21):
    if i == 15:
        print(f"{i} - Stop di sini!")
        break
    if i % 3 == 0:
        print(i, end=" ")
print()

print("\n2. Skip angka habis dibagi 3:")
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print(i, end=" ")
print()

print("\n3. Mencari huruf 'a' dalam 'programming':")
kata = "programming"
for i, huruf in enumerate(kata):
    if huruf == 'a':
        print(f"Huruf 'a' ditemukan di posisi {i}")
        break
else:
    print("Huruf 'a' tidak ditemukan")

# SOLUSI LATIHAN 5: Nested Loops - Patterns
print("\n\n=== SOLUSI LATIHAN 5: NESTED LOOPS - PATTERNS ===")

print("1. Persegi bintang 4x4:")
for i in range(4):
    for j in range(4):
        print("*", end="")
    print()

print("\n2. Segitiga angka:")
for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end="")
    print()

print("\n3. Segitiga terbalik:")
for i in range(5, 0, -1):
    for j in range(i):
        print("*", end="")
    print()

# SOLUSI LATIHAN 6: Aplikasi Praktis
print("\n\n=== SOLUSI LATIHAN 6: APLIKASI PRAKTIS ===")

print("1. Faktorial 6:")
n = 6
faktorial = 1
print(f"Menghitung {n}!:")
for i in range(1, n + 1):
    faktorial *= i
    print(f"{i}! = {faktorial}")

print("\n2. Fibonacci 8 angka:")
n = 8
fib = [0, 1]
for i in range(2, n):
    next_fib = fib[i-1] + fib[i-2]
    fib.append(next_fib)
print(f"Fibonacci {n} angka: {fib}")

print("\n3. Cek prima 29:")
num = 29
is_prime = True
if num < 2:
    is_prime = False
else:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
print(f"{num} {'adalah' if is_prime else 'bukan'} bilangan prima")

print("\n4. Hitung vokal dalam 'Python Programming':")
kalimat = "Python Programming"
vokal = "aeiouAEIOU"
jumlah_vokal = 0
vokal_ditemukan = []
for huruf in kalimat:
    if huruf in vokal:
        jumlah_vokal += 1
        vokal_ditemukan.append(huruf)
print(f"Vokal ditemukan: {vokal_ditemukan}")
print(f"Total vokal: {jumlah_vokal}")

# SOLUSI LATIHAN 7: List Comprehension
print("\n\n=== SOLUSI LATIHAN 7: LIST COMPREHENSION ===")

print("1. Squares menggunakan list comprehension:")
squares = [i ** 2 for i in range(1, 6)]
print(f"Squares: {squares}")

print("\n2. Even numbers menggunakan list comprehension:")
even_numbers = [i for i in range(1, 21) if i % 2 == 0]
print(f"Even numbers: {even_numbers}")

print("\n3. Word lengths menggunakan list comprehension:")
words = ["python", "java", "javascript"]
word_lengths = [len(word) for word in words]
print(f"Word lengths: {word_lengths}")

# SOLUSI LATIHAN 8: Multiplication Table
print("\n\n=== SOLUSI LATIHAN 8: MULTIPLICATION TABLE ===")

print("Tabel perkalian 1-5:")
# Header
print("   ", end="")
for j in range(1, 6):
    print(f"{j:3d}", end="")
print()

# Baris
for i in range(1, 6):
    print(f"{i}", end="  ")
    for j in range(1, 6):
        hasil = i * j
        print(f"{hasil:3d}", end="")
    print()

# SOLUSI LATIHAN 9: Menu Program
print("\n\n=== SOLUSI LATIHAN 9: MENU PROGRAM ===")

print("Menu Calculator (simulasi):")
inputs = ["1", "2", "3", "4"]
input_idx = 0

while input_idx < len(inputs):
    print("\n=== MENU CALCULATOR ===")
    print("1. Tambah")
    print("2. Kurang") 
    print("3. Kali")
    print("4. Keluar")
    
    pilihan = inputs[input_idx]
    print(f"Pilihan: {pilihan}")
    input_idx += 1
    
    if pilihan == "1":
        print("Operasi: 10 + 5 = 15")
    elif pilihan == "2":
        print("Operasi: 10 - 5 = 5")
    elif pilihan == "3":
        print("Operasi: 10 * 5 = 50")
    elif pilihan == "4":
        print("Terima kasih! Program selesai.")
        break
    else:
        print("Pilihan tidak valid!")

# SOLUSI LATIHAN 10: Advanced Pattern
print("\n\n=== SOLUSI LATIHAN 10: ADVANCED PATTERN ===")

print("Diamond pattern:")
n = 4
# Bagian atas (termasuk tengah)
for i in range(1, n + 1):
    # Spasi
    for j in range(n - i):
        print(" ", end="")
    # Bintang
    for k in range(2 * i - 1):
        print("*", end="")
    print()

# Bagian bawah
for i in range(n - 1, 0, -1):
    # Spasi
    for j in range(n - i):
        print(" ", end="")
    # Bintang
    for k in range(2 * i - 1):
        print("*", end="")
    print()

print("\n" + "="*50)
print("🎉 Selamat! Anda telah menyelesaikan Modul 5!")
print("Lanjutkan ke Modul 6 untuk mempelajari Functions.")
print("="*50)