"""
Modul 5: Latihan Loops (Perulangan)
===================================

Kerjakan latihan-latihan berikut untuk menguji pemahaman Anda tentang perulangan.
"""

print("=== LATIHAN LOOPS (PERULANGAN) ===\n")

# LATIHAN 1: For Loop Dasar
print("=== LATIHAN 1: FOR LOOP DASAR ===")
"""
1. Cetak angka 1 sampai 10
2. Cetak angka genap dari 2 sampai 20
3. Cetak angka dari 50 sampai 40 (mundur)
4. Cetak hasil perkalian 7 dari 7x1 sampai 7x10
"""

print("1. Angka 1-10:")
# Tulis kode Anda di sini:


print("\n2. Angka genap 2-20:")
# Tulis kode Anda di sini:


print("\n3. Angka 50-40 (mundur):")
# Tulis kode Anda di sini:


print("\n4. Tabel perkalian 7:")
# Tulis kode Anda di sini:


# LATIHAN 2: Loop dengan Collections
print("\n\n=== LATIHAN 2: LOOP DENGAN COLLECTIONS ===")
"""
Diberikan data berikut:
- nama_siswa = ["Alice", "Bob", "Charlie", "Diana", "Eva"]
- nilai_siswa = [85, 92, 78, 96, 88]

Tugas:
1. Tampilkan daftar siswa dengan nomor urut
2. Tampilkan nama siswa dan nilainya
3. Hitung dan tampilkan rata-rata nilai
4. Tampilkan siswa dengan nilai tertinggi
"""

nama_siswa = ["Alice", "Bob", "Charlie", "Diana", "Eva"]
nilai_siswa = [85, 92, 78, 96, 88]

print("1. Daftar siswa:")
# Tulis kode Anda di sini:


print("\n2. Nama dan nilai siswa:")
# Tulis kode Anda di sini:


print("\n3. Rata-rata nilai:")
# Tulis kode Anda di sini:


print("\n4. Siswa dengan nilai tertinggi:")
# Tulis kode Anda di sini:


# LATIHAN 3: While Loop
print("\n\n=== LATIHAN 3: WHILE LOOP ===")
"""
1. Buat countdown dari 10 ke 1, lalu cetak "Happy New Year!"
2. Hitung jumlah digit dalam angka 12345 menggunakan while loop
3. Buat program yang terus meminta input hingga user memasukkan "stop"
   (simulasi dengan list input)
"""

print("1. Countdown New Year:")
# Tulis kode Anda di sini:


print("\n2. Menghitung digit dalam 12345:")
number = 12345
# Tulis kode Anda di sini:


print("\n3. Input processor (simulasi):")
inputs = ["hello", "world", "python", "stop"]  # Simulasi input
# Tulis kode Anda di sini:


# LATIHAN 4: Loop Control (break, continue)
print("\n\n=== LATIHAN 4: LOOP CONTROL ===")
"""
1. Dari angka 1-20, cetak hanya angka yang habis dibagi 3, 
   tapi hentikan jika ketemu angka 15
2. Dari angka 1-10, skip angka yang habis dibagi 3
3. Cari huruf 'a' dalam kata "programming", tampilkan posisinya
"""

print("1. Angka habis dibagi 3, stop di 15:")
# Tulis kode Anda di sini:


print("\n2. Skip angka habis dibagi 3:")
# Tulis kode Anda di sini:


print("\n3. Mencari huruf 'a' dalam 'programming':")
# Tulis kode Anda di sini:


# LATIHAN 5: Nested Loops - Patterns
print("\n\n=== LATIHAN 5: NESTED LOOPS - PATTERNS ===")
"""
Buat pattern berikut menggunakan nested loops:

1. Persegi bintang 4x4:
   ****
   ****
   ****
   ****

2. Segitiga angka:
   1
   12
   123
   1234

3. Segitiga terbalik:
   *****
   ****
   ***
   **
   *
"""

print("1. Persegi bintang 4x4:")
# Tulis kode Anda di sini:


print("\n2. Segitiga angka:")
# Tulis kode Anda di sini:


print("\n3. Segitiga terbalik:")
# Tulis kode Anda di sini:


# LATIHAN 6: Aplikasi Praktis
print("\n\n=== LATIHAN 6: APLIKASI PRAKTIS ===")
"""
1. Buat program untuk menghitung faktorial dari angka 6
2. Generate deret Fibonacci 8 angka pertama
3. Cek apakah angka 29 adalah bilangan prima
4. Hitung jumlah huruf vokal dalam kalimat "Python Programming"
"""

print("1. Faktorial 6:")
# Tulis kode Anda di sini:


print("\n2. Fibonacci 8 angka:")
# Tulis kode Anda di sini:


print("\n3. Cek prima 29:")
# Tulis kode Anda di sini:


print("\n4. Hitung vokal dalam 'Python Programming':")
# Tulis kode Anda di sini:


# LATIHAN 7: List Comprehension
print("\n\n=== LATIHAN 7: LIST COMPREHENSION ===")
"""
Ubah loop berikut menjadi list comprehension:

1. squares = []
   for i in range(1, 6):
       squares.append(i ** 2)

2. even_numbers = []
   for i in range(1, 21):
       if i % 2 == 0:
           even_numbers.append(i)

3. word_lengths = []
   words = ["python", "java", "javascript"]
   for word in words:
       word_lengths.append(len(word))
"""

print("1. Squares menggunakan list comprehension:")
# Tulis kode Anda di sini:


print("\n2. Even numbers menggunakan list comprehension:")
# Tulis kode Anda di sini:


print("\n3. Word lengths menggunakan list comprehension:")
words = ["python", "java", "javascript"]
# Tulis kode Anda di sini:


# LATIHAN 8: Multiplication Table
print("\n\n=== LATIHAN 8: MULTIPLICATION TABLE ===")
"""
Buat tabel perkalian 1-5 x 1-5 dengan format yang rapi:
    1  2  3  4  5
1   1  2  3  4  5
2   2  4  6  8 10
3   3  6  9 12 15
4   4  8 12 16 20
5   5 10 15 20 25
"""

print("Tabel perkalian 1-5:")
# Tulis kode Anda di sini:


# LATIHAN 9: Menu Program
print("\n\n=== LATIHAN 9: MENU PROGRAM ===")
"""
Buat simulasi menu program sederhana:
1. Tambah
2. Kurang
3. Kali
4. Keluar

Program terus berjalan sampai user pilih "Keluar"
(Gunakan list untuk simulasi input: ["1", "2", "3", "4"])
"""

print("Menu Calculator (simulasi):")
inputs = ["1", "2", "3", "4"]  # Simulasi input user
# Tulis kode Anda di sini:


# LATIHAN 10: Advanced Pattern
print("\n\n=== LATIHAN 10: ADVANCED PATTERN ===")
"""
Buat pattern diamond berikut:
   *
  ***
 *****
*******
 *****
  ***
   *
"""

print("Diamond pattern:")
# Tulis kode Anda di sini:


print("\n" + "="*50)
print("Selesaikan semua latihan, lalu cek solutions.py")
print("="*50)