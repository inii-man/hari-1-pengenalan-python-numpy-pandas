# Modul 5: Loops (Perulangan)

## 🎯 Tujuan Pembelajaran

Setelah mempelajari modul ini, Anda akan:

- Memahami konsep perulangan dalam programming
- Menguasai penggunaan for loop dan while loop
- Dapat menggunakan loop control statements
- Memahami nested loops dan kapan menggunakannya

## 🔄 Konsep Perulangan

Perulangan (loop) adalah struktur kontrol yang memungkinkan kita menjalankan blok kode berulang kali. Python memiliki dua jenis loop utama:

- **For Loop**: untuk iterasi yang sudah diketahui jumlahnya
- **While Loop**: untuk iterasi berdasarkan kondisi

## 🔢 For Loop

### Sintaks Dasar:

```python
for variable in sequence:
    # blok kode yang diulang
```

### 1. Loop dengan Range:

```python
# Mencetak angka 0-4
for i in range(5):
    print(i)

# Mencetak angka 1-5
for i in range(1, 6):
    print(i)

# Mencetak angka dengan step
for i in range(0, 10, 2):  # 0, 2, 4, 6, 8
    print(i)

# Mundur
for i in range(10, 0, -1):  # 10, 9, 8, ..., 1
    print(i)
```

### 2. Loop dengan List:

```python
buah = ["apel", "jeruk", "pisang", "mangga"]

# Iterasi langsung
for item in buah:
    print(f"Saya suka {item}")

# Iterasi dengan index
for i in range(len(buah)):
    print(f"{i+1}. {buah[i]}")

# Enumerate (mendapat index dan value)
for index, item in enumerate(buah):
    print(f"{index}: {item}")

# Enumerate dengan start
for index, item in enumerate(buah, 1):
    print(f"{index}. {item}")
```

### 3. Loop dengan String:

```python
kata = "Python"
for huruf in kata:
    print(huruf)

# Dengan index
for i, huruf in enumerate(kata):
    print(f"Index {i}: {huruf}")
```

### 4. Loop dengan Dictionary:

```python
mahasiswa = {
    "nama": "John",
    "umur": 20,
    "jurusan": "Informatika"
}

# Iterasi keys
for key in mahasiswa:
    print(key)

# Iterasi values
for value in mahasiswa.values():
    print(value)

# Iterasi key-value pairs
for key, value in mahasiswa.items():
    print(f"{key}: {value}")
```

## ⏰ While Loop

### Sintaks Dasar:

```python
while kondisi:
    # blok kode yang diulang
```

### Contoh Penggunaan:

```python
# Countdown
count = 5
while count > 0:
    print(f"Countdown: {count}")
    count -= 1
print("Blast off!")

# Input validation
while True:
    umur = input("Masukkan umur (0-120): ")
    if umur.isdigit() and 0 <= int(umur) <= 120:
        break
    print("Umur tidak valid!")

print(f"Umur Anda: {umur}")
```

### Infinite Loop (Hati-hati!):

```python
# ❌ Infinite loop - hindari ini!
# while True:
#     print("Loop tak terbatas")

# ✅ Infinite loop dengan exit condition
while True:
    user_input = input("Ketik 'quit' untuk keluar: ")
    if user_input == 'quit':
        break
    print(f"Anda mengetik: {user_input}")
```

## 🎮 Loop Control Statements

### 1. Break - Keluar dari Loop:

```python
# Mencari angka dalam list
angka = [1, 3, 5, 7, 9, 2, 4, 6, 8]
target = 7

for num in angka:
    if num == target:
        print(f"Angka {target} ditemukan!")
        break
    print(f"Memeriksa: {num}")
```

### 2. Continue - Skip Iterasi:

```python
# Mencetak hanya angka ganjil
for i in range(1, 11):
    if i % 2 == 0:  # Jika genap
        continue    # Skip ke iterasi berikutnya
    print(f"Angka ganjil: {i}")
```

### 3. Pass - Placeholder:

```python
# Placeholder untuk implementasi nanti
for i in range(5):
    if i == 2:
        pass  # TODO: implementasi nanti
    else:
        print(i)
```

### 4. Else dengan Loop:

```python
# Else dijalankan jika loop selesai normal (tidak break)
for i in range(3):
    print(f"Iterasi {i}")
else:
    print("Loop selesai normal")

# Dengan break
for i in range(3):
    if i == 1:
        break
    print(f"Iterasi {i}")
else:
    print("Ini tidak akan muncul karena ada break")
```

## 🏗️ Nested Loops

Loop di dalam loop:

### Contoh 1: Tabel Perkalian:

```python
print("Tabel Perkalian 1-5:")
for i in range(1, 6):
    for j in range(1, 6):
        hasil = i * j
        print(f"{hasil:2d}", end=" ")
    print()  # New line setelah setiap baris
```

### Contoh 2: Pola Bintang:

```python
# Segitiga bintang
for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()

# Output:
# *
# **
# ***
# ****
# *****
```

### Contoh 3: Iterasi Matrix:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for baris in matrix:
    for elemen in baris:
        print(f"{elemen:2d}", end=" ")
    print()
```

## 🎨 Pattern Exercises

### 1. Pola Angka:

```python
# Pola segitiga angka
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# Output:
# 1
# 12
# 123
# 1234
# 12345
```

### 2. Pola Piramida:

```python
# Piramida bintang
for i in range(1, 6):
    # Spasi
    for j in range(6 - i):
        print(" ", end="")
    # Bintang
    for k in range(2 * i - 1):
        print("*", end="")
    print()

# Output:
#     *
#    ***
#   *****
#  *******
# *********
```

## 📊 List Comprehension

Cara singkat membuat list dengan loop:

```python
# Cara biasa
squares = []
for i in range(1, 6):
    squares.append(i ** 2)

# List comprehension
squares = [i ** 2 for i in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]

# Dengan kondisi
even_squares = [i ** 2 for i in range(1, 11) if i % 2 == 0]
print(even_squares)  # [4, 16, 36, 64, 100]

# Nested list comprehension
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(matrix)  # [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
```

## 💡 Tips dan Best Practices

### 1. Pilih Loop yang Tepat:

```python
# ✅ Gunakan for jika tahu jumlah iterasi
for i in range(10):
    print(i)

# ✅ Gunakan while untuk kondisi
while user_input != 'quit':
    user_input = input("Command: ")
```

### 2. Hindari Infinite Loop:

```python
# ❌ Berbahaya
# while True:
#     pass

# ✅ Selalu ada exit condition
while True:
    if some_condition:
        break
```

### 3. Gunakan Enumerate:

```python
# ❌ Tidak pythonic
items = ['a', 'b', 'c']
for i in range(len(items)):
    print(f"{i}: {items[i]}")

# ✅ Pythonic
for i, item in enumerate(items):
    print(f"{i}: {item}")
```

### 4. Performa dengan Range:

```python
# ✅ Efficient untuk angka besar
for i in range(1000000):
    pass  # range tidak membuat list di memory
```

## 🧮 Contoh Aplikasi Praktis

### 1. Menghitung Faktorial:

```python
def faktorial(n):
    hasil = 1
    for i in range(1, n + 1):
        hasil *= i
    return hasil

print(f"5! = {faktorial(5)}")  # 120
```

### 2. Mencari Bilangan Prima:

```python
def is_prima(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print("Bilangan prima 1-20:")
for num in range(1, 21):
    if is_prima(num):
        print(num, end=" ")
print()
```

### 3. Menu Program:

```python
def menu_program():
    while True:
        print("\n=== MENU ===")
        print("1. Tambah")
        print("2. Kurang")
        print("3. Keluar")

        pilihan = input("Pilih (1-3): ")

        if pilihan == '1':
            a = float(input("Angka 1: "))
            b = float(input("Angka 2: "))
            print(f"Hasil: {a + b}")
        elif pilihan == '2':
            a = float(input("Angka 1: "))
            b = float(input("Angka 2: "))
            print(f"Hasil: {a - b}")
        elif pilihan == '3':
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak valid!")

# menu_program()  # Uncomment untuk menjalankan
```

## ⚠️ Common Mistakes

### 1. Infinite Loop:

```python
# ❌ Lupa update counter
i = 0
while i < 5:
    print(i)
    # Lupa: i += 1

# ✅ Update counter
i = 0
while i < 5:
    print(i)
    i += 1
```

### 2. Off-by-One Error:

```python
# ❌ Tidak include 10
for i in range(1, 10):
    print(i)  # 1-9

# ✅ Include 10
for i in range(1, 11):
    print(i)  # 1-10
```

### 3. Modifying List While Iterating:

```python
# ❌ Berbahaya
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    if num % 2 == 0:
        numbers.remove(num)  # Dapat menyebabkan error

# ✅ Gunakan copy atau list comprehension
numbers = [1, 2, 3, 4, 5]
numbers = [num for num in numbers if num % 2 != 0]
```

---

**Lanjut ke:** [Modul 6 - Functions](../06_functions/)
