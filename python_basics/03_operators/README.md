# Modul 3: Operators

## 🎯 Tujuan Pembelajaran

Setelah mempelajari modul ini, Anda akan:

- Memahami berbagai jenis operator dalam Python
- Dapat menggunakan operator aritmatika untuk perhitungan
- Memahami operator perbandingan dan logika
- Mengetahui prioritas operator (operator precedence)

## 🧮 Operator Aritmatika

Digunakan untuk operasi matematika:

```python
a = 10
b = 3

print(a + b)    # 13 (penjumlahan)
print(a - b)    # 7  (pengurangan)
print(a * b)    # 30 (perkalian)
print(a / b)    # 3.333... (pembagian float)
print(a // b)   # 3  (pembagian integer/floor division)
print(a % b)    # 1  (modulus/sisa bagi)
print(a ** b)   # 1000 (pangkat)
```

### Operator Unary:

```python
x = 5
print(+x)   # 5  (unary plus)
print(-x)   # -5 (unary minus)
```

## 🔍 Operator Perbandingan

Menghasilkan nilai boolean (True/False):

```python
a = 10
b = 5

print(a == b)   # False (sama dengan)
print(a != b)   # True  (tidak sama dengan)
print(a > b)    # True  (lebih besar)
print(a < b)    # False (lebih kecil)
print(a >= b)   # True  (lebih besar atau sama)
print(a <= b)   # False (lebih kecil atau sama)
```

### Perbandingan String:

```python
nama1 = "Alice"
nama2 = "Bob"
print(nama1 == nama2)   # False
print(nama1 < nama2)    # True (berdasarkan alphabetical order)
```

### Perbandingan Chaining:

```python
x = 15
print(10 < x < 20)      # True (sama dengan: 10 < x and x < 20)
print(5 <= x <= 10)     # False
```

## 🧠 Operator Logika

Untuk operasi boolean:

```python
a = True
b = False

print(a and b)  # False (dan)
print(a or b)   # True  (atau)
print(not a)    # False (tidak)
print(not b)    # True
```

### Dengan Kondisi:

```python
umur = 20
nilai = 85

# Bisa masuk universitas jika umur >= 18 DAN nilai >= 80
bisa_masuk = umur >= 18 and nilai >= 80
print(bisa_masuk)  # True

# Dapat beasiswa jika nilai >= 90 ATAU dari keluarga kurang mampu
keluarga_kurang_mampu = True
dapat_beasiswa = nilai >= 90 or keluarga_kurang_mampu
print(dapat_beasiswa)  # True
```

## 🔄 Operator Assignment

Untuk memberikan nilai ke variable:

```python
x = 10          # Assignment dasar

# Compound assignment
x += 5          # x = x + 5  -> 15
x -= 3          # x = x - 3  -> 12
x *= 2          # x = x * 2  -> 24
x /= 4          # x = x / 4  -> 6.0
x //= 2         # x = x // 2 -> 3.0
x %= 2          # x = x % 2  -> 1.0
x **= 3         # x = x ** 3 -> 1.0
```

## 🔗 Operator Membership

Untuk mengecek keanggotaan dalam sequence:

```python
# Dengan string
teks = "Hello World"
print("Hello" in teks)      # True
print("Python" in teks)     # False
print("World" not in teks)  # False

# Dengan list
angka = [1, 2, 3, 4, 5]
print(3 in angka)           # True
print(6 not in angka)       # True
```

## 🆔 Operator Identity

Untuk mengecek identitas objek:

```python
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)   # True  (nilai sama)
print(a is b)   # False (objek berbeda)
print(a is c)   # True  (objek sama)

# Dengan None
nilai = None
print(nilai is None)        # True
print(nilai is not None)    # False
```

## 📊 Operator Bitwise

Untuk operasi bit-level (jarang digunakan pemula):

```python
a = 5   # 101 dalam binary
b = 3   # 011 dalam binary

print(a & b)    # 1   (AND)
print(a | b)    # 7   (OR)
print(a ^ b)    # 6   (XOR)
print(~a)       # -6  (NOT)
print(a << 1)   # 10  (Left shift)
print(a >> 1)   # 2   (Right shift)
```

## ⚡ Prioritas Operator (Operator Precedence)

Dari prioritas tertinggi ke terendah:

1. `()` - Parentheses
2. `**` - Exponentiation
3. `+x`, `-x`, `~x` - Unary plus, minus, bitwise NOT
4. `*`, `/`, `//`, `%` - Multiplication, division, floor division, modulus
5. `+`, `-` - Addition, subtraction
6. `<<`, `>>` - Bitwise shifts
7. `&` - Bitwise AND
8. `^` - Bitwise XOR
9. `|` - Bitwise OR
10. `==`, `!=`, `<`, `<=`, `>`, `>=`, `is`, `is not`, `in`, `not in` - Comparisons
11. `not` - Boolean NOT
12. `and` - Boolean AND
13. `or` - Boolean OR

### Contoh Prioritas:

```python
# Tanpa parentheses
hasil1 = 2 + 3 * 4      # 14 (bukan 20)
hasil2 = 10 - 4 / 2     # 8.0 (bukan 3.0)

# Dengan parentheses
hasil3 = (2 + 3) * 4    # 20
hasil4 = (10 - 4) / 2   # 3.0

print(f"{hasil1}, {hasil2}, {hasil3}, {hasil4}")
```

## 💡 Tips dan Best Practices

### 1. Gunakan parentheses untuk kejelasan:

```python
# ❌ Tidak jelas
result = a + b * c / d

# ✅ Jelas
result = a + ((b * c) / d)
```

### 2. Hati-hati dengan pembagian:

```python
# Python 3: pembagian selalu menghasilkan float
print(10 / 3)    # 3.3333333333333335
print(10 // 3)   # 3 (integer division)
```

### 3. Gunakan operator yang tepat untuk perbandingan:

```python
# ❌ Jangan gunakan is untuk nilai
x = 1000
print(x is 1000)    # Mungkin False (implementation dependent)

# ✅ Gunakan == untuk nilai
print(x == 1000)    # True

# ✅ Gunakan is untuk None
value = None
print(value is None)    # True
```

### 4. Short-circuit evaluation:

```python
# and: jika kiri False, kanan tidak dievaluasi
def fungsi_mahal():
    print("Fungsi dipanggil!")
    return True

x = False
result = x and fungsi_mahal()  # "Fungsi dipanggil!" tidak muncul

# or: jika kiri True, kanan tidak dievaluasi
y = True
result = y or fungsi_mahal()   # "Fungsi dipanggil!" tidak muncul
```

## 🧪 Contoh Praktis

### Kalkulator Sederhana:

```python
a = 15
b = 4

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} % {b} = {a % b}")
print(f"{a} ** {b} = {a ** b}")
```

### Validasi Input:

```python
umur = 20
nilai = 85

# Validasi umur
umur_valid = 0 <= umur <= 150
print(f"Umur valid: {umur_valid}")

# Validasi nilai
nilai_valid = 0 <= nilai <= 100
print(f"Nilai valid: {nilai_valid}")

# Lulus jika nilai >= 70 dan umur >= 17
lulus = nilai >= 70 and umur >= 17
print(f"Lulus: {lulus}")
```

## ❗ Common Mistakes

### 1. Menggunakan = untuk perbandingan:

```python
# ❌ Assignment, bukan comparison
if x = 5:  # SyntaxError!
    pass

# ✅ Comparison
if x == 5:
    pass
```

### 2. Floating point precision:

```python
# ❌ Mungkin tidak benar
print(0.1 + 0.2 == 0.3)  # False!

# ✅ Gunakan toleransi
print(abs(0.1 + 0.2 - 0.3) < 1e-10)  # True
```

---

**Lanjut ke:** [Modul 4 - Control Structures](../04_control_structures/)
