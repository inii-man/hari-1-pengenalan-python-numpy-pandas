# Modul 6: Functions

## 🎯 Tujuan Pembelajaran

Setelah mempelajari modul ini, Anda akan:

- Memahami konsep dan kegunaan functions
- Dapat membuat dan menggunakan functions
- Memahami parameters, arguments, dan return values
- Mengetahui scope variables dan lambda functions

## 🔧 Apa itu Function?

Function adalah blok kode yang dapat digunakan berulang kali. Function membantu:

- **Reusability**: Kode dapat digunakan berkali-kali
- **Modularity**: Memecah program menjadi bagian-bagian kecil
- **Maintenance**: Mudah untuk debug dan update
- **Readability**: Kode lebih mudah dibaca dan dipahami

## 📝 Sintaks Dasar Function

```python
def nama_function(parameter):
    """Docstring (opsional)"""
    # blok kode
    return nilai  # opsional
```

### Contoh Function Sederhana:

```python
def sapa():
    """Function untuk menyapa"""
    print("Halo, selamat datang!")

# Memanggil function
sapa()  # Output: Halo, selamat datang!
```

## 🎯 Parameters dan Arguments

### Function dengan Parameter:

```python
def sapa_nama(nama):
    """Function dengan satu parameter"""
    print(f"Halo, {nama}!")

def tambah(a, b):
    """Function dengan dua parameter"""
    hasil = a + b
    print(f"{a} + {b} = {hasil}")

# Memanggil function dengan arguments
sapa_nama("Alice")     # Output: Halo, Alice!
tambah(5, 3)          # Output: 5 + 3 = 8
```

### Default Parameters:

```python
def sapa_dengan_titel(nama, titel="Mr."):
    """Function dengan default parameter"""
    print(f"Halo, {titel} {nama}!")

sapa_dengan_titel("John")           # Output: Halo, Mr. John!
sapa_dengan_titel("Jane", "Ms.")    # Output: Halo, Ms. Jane!
```

### Keyword Arguments:

```python
def perkenalan(nama, umur, kota):
    print(f"Nama: {nama}, Umur: {umur}, Kota: {kota}")

# Positional arguments
perkenalan("Alice", 25, "Jakarta")

# Keyword arguments
perkenalan(kota="Bandung", nama="Bob", umur=30)

# Mixed (positional harus sebelum keyword)
perkenalan("Charlie", umur=28, kota="Surabaya")
```

## 🔄 Return Values

### Function yang Mengembalikan Nilai:

```python
def kuadrat(x):
    """Mengembalikan kuadrat dari x"""
    return x ** 2

def luas_persegi_panjang(panjang, lebar):
    """Menghitung luas persegi panjang"""
    return panjang * lebar

# Menggunakan return value
hasil = kuadrat(5)
print(hasil)  # 25

luas = luas_persegi_panjang(10, 5)
print(f"Luas: {luas}")  # Luas: 50
```

### Multiple Return Values:

```python
def bagi_dan_sisa(dividend, divisor):
    """Mengembalikan hasil bagi dan sisa"""
    hasil_bagi = dividend // divisor
    sisa = dividend % divisor
    return hasil_bagi, sisa

# Unpacking multiple returns
bagi, sisa = bagi_dan_sisa(17, 5)
print(f"17 ÷ 5 = {bagi} sisa {sisa}")
```

## 📊 Variable Arguments

### \*args (Variable Positional Arguments):

```python
def jumlahkan(*angka):
    """Menjumlahkan sejumlah angka"""
    total = 0
    for num in angka:
        total += num
    return total

print(jumlahkan(1, 2, 3))        # 6
print(jumlahkan(1, 2, 3, 4, 5))  # 15
```

### \*\*kwargs (Variable Keyword Arguments):

```python
def info_mahasiswa(**data):
    """Menampilkan info mahasiswa"""
    for key, value in data.items():
        print(f"{key}: {value}")

info_mahasiswa(nama="Alice", umur=20, jurusan="Informatika")
info_mahasiswa(nama="Bob", umur=22, kota="Jakarta", ipk=3.5)
```

### Kombinasi \*args dan \*\*kwargs:

```python
def fungsi_fleksibel(wajib, *args, **kwargs):
    print(f"Parameter wajib: {wajib}")
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")

fungsi_fleksibel("test", 1, 2, 3, nama="Alice", umur=20)
```

## 🌍 Scope Variables

### Local vs Global Scope:

```python
# Global variable
x = 10

def test_scope():
    # Local variable
    x = 20
    print(f"Dalam function: x = {x}")

test_scope()              # Output: Dalam function: x = 20
print(f"Luar function: x = {x}")  # Output: Luar function: x = 10
```

### Global Keyword:

```python
counter = 0

def increment():
    global counter
    counter += 1

print(counter)  # 0
increment()
print(counter)  # 1
```

### Nonlocal Keyword:

```python
def outer():
    x = 10

    def inner():
        nonlocal x
        x = 20

    inner()
    print(x)  # 20

outer()
```

## ⚡ Lambda Functions

Lambda adalah function anonymous (tanpa nama) untuk operasi sederhana:

```python
# Function biasa
def kuadrat(x):
    return x ** 2

# Lambda equivalent
kuadrat_lambda = lambda x: x ** 2

print(kuadrat(5))        # 25
print(kuadrat_lambda(5)) # 25

# Lambda dengan multiple parameters
tambah = lambda a, b: a + b
print(tambah(3, 4))      # 7

# Lambda dalam function lain
def buat_pengali(n):
    return lambda x: x * n

kali_dua = buat_pengali(2)
kali_tiga = buat_pengali(3)

print(kali_dua(5))   # 10
print(kali_tiga(5))  # 15
```

## 🔄 Recursion

Function yang memanggil dirinya sendiri:

```python
def faktorial(n):
    """Menghitung faktorial menggunakan recursion"""
    if n <= 1:
        return 1
    else:
        return n * faktorial(n - 1)

print(faktorial(5))  # 120

def fibonacci(n):
    """Menghitung fibonacci ke-n"""
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(6))  # 8
```

## 📚 Docstrings

Dokumentasi untuk function:

```python
def hitung_luas_lingkaran(radius):
    """
    Menghitung luas lingkaran berdasarkan radius.

    Args:
        radius (float): Jari-jari lingkaran

    Returns:
        float: Luas lingkaran

    Example:
        >>> hitung_luas_lingkaran(5)
        78.54
    """
    import math
    return math.pi * radius ** 2

# Mengakses docstring
print(hitung_luas_lingkaran.__doc__)
help(hitung_luas_lingkaran)
```

## 🛠️ Built-in Functions Berguna

Python menyediakan banyak built-in functions:

```python
# Math functions
print(abs(-5))      # 5
print(max(1,5,3))   # 5
print(min(1,5,3))   # 1
print(sum([1,2,3])) # 6
print(round(3.14159, 2))  # 3.14

# Type functions
print(type(5))      # <class 'int'>
print(len("hello")) # 5
print(str(123))     # "123"
print(int("123"))   # 123

# Iteration functions
numbers = [1, 2, 3, 4, 5]
print(list(map(lambda x: x*2, numbers)))  # [2, 4, 6, 8, 10]
print(list(filter(lambda x: x%2==0, numbers)))  # [2, 4]

# Other useful functions
print(range(5))           # range(0, 5)
print(enumerate(['a','b','c']))  # enumerate object
print(zip([1,2], ['a','b']))     # zip object
```

## 💡 Best Practices

### 1. Gunakan nama function yang deskriptif:

```python
# ❌ Tidak jelas
def calc(x, y):
    return x * y

# ✅ Jelas
def hitung_luas_persegi_panjang(panjang, lebar):
    return panjang * lebar
```

### 2. Function harus melakukan satu tugas:

```python
# ❌ Function melakukan terlalu banyak
def proses_data(data):
    # validate, clean, transform, save
    pass

# ✅ Pecah menjadi function terpisah
def validate_data(data):
    pass

def clean_data(data):
    pass
```

### 3. Gunakan docstrings:

```python
def hitung_pajak(gaji, rate=0.1):
    """
    Menghitung pajak berdasarkan gaji dan rate.

    Args:
        gaji (float): Gaji bulanan
        rate (float): Rate pajak (default 0.1)

    Returns:
        float: Jumlah pajak
    """
    return gaji * rate
```

### 4. Hindari side effects:

```python
# ❌ Function mengubah global state
total = 0
def tambah_ke_total(nilai):
    global total
    total += nilai

# ✅ Function pure
def tambah(a, b):
    return a + b
```

## 🧪 Contoh Praktis

### Kalkulator Sederhana:

```python
def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Pembagian dengan nol!"

def kalkulator(operasi, a, b):
    operasi_map = {
        '+': tambah,
        '-': kurang,
        '*': kali,
        '/': bagi
    }

    if operasi in operasi_map:
        return operasi_map[operasi](a, b)
    else:
        return "Operasi tidak valid!"

# Penggunaan
print(kalkulator('+', 5, 3))  # 8
print(kalkulator('/', 10, 2)) # 5.0
```

---

**Lanjut ke:** [Modul 7 - Data Structures](../07_data_structures/)
