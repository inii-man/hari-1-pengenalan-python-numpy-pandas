# Modul 7: Data Structures

## 🎯 Tujuan Pembelajaran

Setelah mempelajari modul ini, Anda akan:

- Memahami berbagai struktur data Python
- Dapat menggunakan Lists, Tuples, Dictionaries, dan Sets
- Mengetahui kapan menggunakan struktur data yang tepat
- Memahami methods dan operations untuk setiap struktur data

## 📋 Lists

List adalah koleksi terurut yang mutable (dapat diubah):

```python
# Membuat list
buah = ["apel", "jeruk", "pisang"]
angka = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]

# Mengakses elemen
print(buah[0])    # apel
print(buah[-1])   # pisang (dari belakang)

# Slicing
print(angka[1:4])  # [2, 3, 4]
print(angka[:3])   # [1, 2, 3]
print(angka[2:])   # [3, 4, 5]

# List methods
buah.append("mangga")        # Tambah di akhir
buah.insert(1, "anggur")     # Sisip di index 1
buah.remove("jeruk")         # Hapus item
buah.pop()                   # Hapus dan return item terakhir
buah.sort()                  # Urutkan
buah.reverse()               # Balik urutan
```

## 🔒 Tuples

Tuple adalah koleksi terurut yang immutable (tidak dapat diubah):

```python
# Membuat tuple
koordinat = (10, 20)
warna = ("merah", "hijau", "biru")
data = (1, "hello", 3.14)

# Mengakses elemen (sama seperti list)
print(koordinat[0])  # 10
print(warna[-1])     # biru

# Tuple packing/unpacking
point = (5, 10)
x, y = point  # x=5, y=10

# Tuple methods (terbatas)
print(warna.count("merah"))  # 1
print(warna.index("hijau"))  # 1
```

## 🗂️ Dictionaries

Dictionary adalah koleksi key-value pairs yang mutable:

```python
# Membuat dictionary
mahasiswa = {
    "nama": "Alice",
    "umur": 20,
    "jurusan": "Informatika"
}

# Mengakses nilai
print(mahasiswa["nama"])        # Alice
print(mahasiswa.get("umur"))    # 20
print(mahasiswa.get("ipk", 0))  # 0 (default jika key tidak ada)

# Menambah/mengubah
mahasiswa["ipk"] = 3.75
mahasiswa["umur"] = 21

# Dictionary methods
print(mahasiswa.keys())     # dict_keys(['nama', 'umur', 'jurusan', 'ipk'])
print(mahasiswa.values())   # dict_values(['Alice', 21, 'Informatika', 3.75])
print(mahasiswa.items())    # dict_items([...])

# Iterasi
for key in mahasiswa:
    print(f"{key}: {mahasiswa[key]}")

for key, value in mahasiswa.items():
    print(f"{key}: {value}")
```

## 🎲 Sets

Set adalah koleksi unik yang unordered:

```python
# Membuat set
angka = {1, 2, 3, 4, 5}
huruf = set("hello")  # {'h', 'e', 'l', 'o'}

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1.union(set2))         # {1, 2, 3, 4, 5, 6}
print(set1.intersection(set2))   # {3, 4}
print(set1.difference(set2))     # {1, 2}

# Set methods
angka.add(6)        # Tambah elemen
angka.remove(1)     # Hapus elemen
angka.discard(10)   # Hapus jika ada (tidak error jika tidak ada)
```

## 🧵 String Methods

String memiliki banyak methods berguna:

```python
text = "Python Programming"

# Case methods
print(text.upper())      # PYTHON PROGRAMMING
print(text.lower())      # python programming
print(text.title())      # Python Programming
print(text.capitalize()) # Python programming

# Search methods
print(text.find("Programming"))  # 7
print(text.count("o"))          # 2
print(text.startswith("Python")) # True
print(text.endswith("ing"))     # True

# Modification methods
print(text.replace("Python", "Java"))  # Java Programming
print(text.strip())                    # Hapus whitespace
print(text.split())                    # ['Python', 'Programming']

# Join
words = ["Python", "is", "awesome"]
print(" ".join(words))  # Python is awesome
```

## 🔄 List Comprehensions Advanced

```python
# Basic list comprehension
squares = [x**2 for x in range(1, 6)]  # [1, 4, 9, 16, 25]

# With condition
evens = [x for x in range(1, 11) if x % 2 == 0]  # [2, 4, 6, 8, 10]

# Nested comprehension
matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]

# Dictionary comprehension
square_dict = {x: x**2 for x in range(1, 6)}

# Set comprehension
unique_lengths = {len(word) for word in ["hello", "world", "python"]}
```

---

**Lanjut ke:** [Modul 8 - File Handling](../08_file_handling/)
