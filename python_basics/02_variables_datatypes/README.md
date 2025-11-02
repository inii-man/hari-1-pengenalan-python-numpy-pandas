# Modul 2: Variables dan Data Types

## 🎯 Tujuan Pembelajaran

Setelah mempelajari modul ini, Anda akan:

- Memahami konsep variable dan cara penggunaannya
- Menguasai tipe data dasar Python
- Dapat melakukan konversi tipe data
- Memahami cara input dan output data

## 📝 Apa itu Variable?

Variable adalah wadah untuk menyimpan data yang dapat berubah-ubah. Di Python, variable:

- Tidak perlu dideklarasikan tipe datanya
- Case sensitive (`nama` berbeda dengan `Nama`)
- Tidak boleh diawali angka
- Tidak boleh menggunakan keyword Python

### Aturan Penamaan Variable:

```python
# ✅ BENAR
nama = "John"
umur = 25
nilai_ujian = 85
is_student = True
_private = "hidden"

# ❌ SALAH
2nama = "John"      # Tidak boleh diawali angka
class = "A"         # 'class' adalah keyword
nama-lengkap = ""   # Tidak boleh menggunakan dash
```

### Naming Conventions:

- **snake_case**: untuk variable dan function (direkomendasikan)
- **UPPER_CASE**: untuk konstanta
- **camelCase**: kadang digunakan (tidak direkomendasikan untuk Python)

## 🏷️ Tipe Data Dasar

### 1. String (str)

Untuk teks dan karakter:

```python
nama = "John Doe"
alamat = 'Jakarta'
pesan = """Ini adalah
string multi-baris"""

# String methods berguna
print(nama.upper())      # JOHN DOE
print(nama.lower())      # john doe
print(nama.title())      # John Doe
print(len(nama))         # 8
```

### 2. Integer (int)

Untuk bilangan bulat:

```python
umur = 25
tahun = 2024
suhu = -10

# Operasi matematika
hasil = umur + 5        # 30
kuadrat = umur ** 2     # 625
```

### 3. Float (float)

Untuk bilangan desimal:

```python
tinggi = 175.5
berat = 65.0
pi = 3.14159

# Bisa menggunakan notasi scientific
besar = 1.5e6          # 1500000.0
kecil = 2.3e-4         # 0.00023
```

### 4. Boolean (bool)

Untuk nilai True/False:

```python
is_student = True
is_graduated = False
is_adult = umur >= 18   # True jika umur >= 18

# Nilai yang dianggap False:
# False, 0, 0.0, "", [], {}, None
```

### 5. None

Untuk nilai kosong/tidak ada:

```python
data = None
if data is None:
    print("Data kosong")
```

## 🔄 Type Conversion (Konversi Tipe)

### Explicit Conversion:

```python
# String ke Number
angka_str = "123"
angka_int = int(angka_str)      # 123
angka_float = float(angka_str)  # 123.0

# Number ke String
umur = 25
umur_str = str(umur)            # "25"

# Float ke Integer (membuang desimal)
nilai = 85.7
nilai_int = int(nilai)          # 85

# Boolean Conversion
print(bool(0))          # False
print(bool(1))          # True
print(bool(""))         # False
print(bool("hello"))    # True
```

### Implicit Conversion:

```python
# Python otomatis mengkonversi saat diperlukan
hasil = 10 + 3.5        # 13.5 (int + float = float)
```

## 📥📤 Input dan Output

### Output dengan print():

```python
nama = "John"
umur = 25

# Berbagai cara print
print("Halo")
print("Nama:", nama)
print("Nama saya", nama, "umur", umur)

# String formatting
print(f"Nama saya {nama}, umur {umur} tahun")
print("Nama saya {}, umur {} tahun".format(nama, umur))
print("Nama saya %s, umur %d tahun" % (nama, umur))
```

### Input dari user:

```python
# Input selalu berupa string
nama = input("Masukkan nama: ")
umur_str = input("Masukkan umur: ")
umur = int(umur_str)  # Konversi ke integer

# Input dalam satu baris
umur = int(input("Masukkan umur: "))
```

## 🔍 Mengecek Tipe Data

```python
nama = "John"
umur = 25

print(type(nama))           # <class 'str'>
print(type(umur))           # <class 'int'>
print(isinstance(nama, str)) # True
print(isinstance(umur, str)) # False
```

## 💡 Tips dan Best Practices

### 1. Gunakan nama variable yang deskriptif:

```python
# ❌ Tidak jelas
x = 25
y = "John"

# ✅ Jelas
umur = 25
nama_lengkap = "John"
```

### 2. Konstanta menggunakan UPPER_CASE:

```python
PI = 3.14159
MAX_STUDENTS = 30
DATABASE_URL = "localhost:5432"
```

### 3. Multiple assignment:

```python
# Assign beberapa variable sekaligus
a, b, c = 1, 2, 3
nama, umur = "John", 25

# Assign nilai sama ke beberapa variable
x = y = z = 0
```

### 4. Swap values:

```python
a = 10
b = 20
a, b = b, a  # Sekarang a=20, b=10
```

## ⚠️ Common Mistakes

### 1. Lupa konversi tipe:

```python
# ❌ Error
umur = input("Umur: ")  # "25" (string)
tahun_lahir = 2024 - umur  # Error: tidak bisa kurangi int dengan str

# ✅ Benar
umur = int(input("Umur: "))  # 25 (integer)
tahun_lahir = 2024 - umur    # OK
```

### 2. Menggunakan reserved keywords:

```python
# ❌ Jangan gunakan
class = "A"     # class adalah keyword
def = "function" # def adalah keyword

# ✅ Gunakan alternatif
kelas = "A"
definisi = "function"
```

## 🧪 Latihan Cepat

1. Buat variable untuk menyimpan nama, umur, dan status mahasiswa
2. Konversi string "123.45" menjadi float
3. Buat program input nama dan umur, lalu tampilkan
4. Cek tipe data dari berbagai nilai

---

**Lanjut ke:** [Modul 3 - Operators](../03_operators/)
