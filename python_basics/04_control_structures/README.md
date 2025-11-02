# Modul 4: Control Structures

## 🎯 Tujuan Pembelajaran

Setelah mempelajari modul ini, Anda akan:

- Memahami conditional statements (if, elif, else)
- Dapat membuat nested conditions
- Memahami logical operators dalam conditions
- Dapat menggunakan ternary operator

## 🔀 If Statement

### Basic If Statement:

```python
umur = 18

if umur >= 18:
    print("Anda sudah dewasa")
```

### If-Else Statement:

```python
nilai = 75

if nilai >= 70:
    print("Lulus")
else:
    print("Tidak lulus")
```

### If-Elif-Else Statement:

```python
nilai = 85

if nilai >= 90:
    print("Grade A")
elif nilai >= 80:
    print("Grade B")
elif nilai >= 70:
    print("Grade C")
elif nilai >= 60:
    print("Grade D")
else:
    print("Grade F")
```

## 🧠 Logical Operators

### And Operator:

```python
umur = 20
nilai = 85

if umur >= 18 and nilai >= 80:
    print("Bisa masuk universitas")
```

### Or Operator:

```python
hari = "Sabtu"

if hari == "Sabtu" or hari == "Minggu":
    print("Hari libur")
```

### Not Operator:

```python
is_raining = False

if not is_raining:
    print("Bisa jalan-jalan")
```

## 🏗️ Nested Conditions

```python
cuaca = "cerah"
suhu = 25

if cuaca == "cerah":
    if suhu > 20:
        print("Cuaca bagus untuk piknik")
    else:
        print("Cerah tapi dingin")
else:
    print("Cuaca kurang bagus")
```

## ⚡ Ternary Operator

```python
umur = 20

# Ternary operator (conditional expression)
status = "dewasa" if umur >= 18 else "anak-anak"
print(status)

# Multiple ternary
nilai = 85
grade = "A" if nilai >= 90 else "B" if nilai >= 80 else "C"
print(grade)
```

## 🎯 Membership Operators

```python
buah = ["apel", "jeruk", "pisang"]

if "apel" in buah:
    print("Ada apel")

if "mangga" not in buah:
    print("Tidak ada mangga")
```

## 💡 Best Practices

### 1. Gunakan comparison chaining:

```python
# ✅ Good
if 18 <= umur <= 65:
    print("Usia produktif")

# ❌ Less readable
if umur >= 18 and umur <= 65:
    print("Usia produktif")
```

### 2. Gunakan early return:

```python
def check_grade(nilai):
    if nilai < 0 or nilai > 100:
        return "Nilai tidak valid"

    if nilai >= 90:
        return "A"
    elif nilai >= 80:
        return "B"
    else:
        return "C"
```

---

**Lanjut ke:** [Modul 5 - Loops](../05_loops/)
