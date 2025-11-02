# Modul 9: Error Handling

## 🎯 Tujuan Pembelajaran

Setelah mempelajari modul ini, Anda akan:

- Memahami konsep exceptions dalam Python
- Dapat menggunakan try-except blocks
- Mengetahui jenis-jenis exceptions umum
- Dapat membuat custom exceptions

## ⚠️ Apa itu Exceptions?

Exception adalah error yang terjadi saat program berjalan. Python memiliki sistem error handling yang powerful untuk menangani exceptions.

## 🛡️ Try-Except Blocks

### Basic Try-Except:

```python
try:
    angka = int(input("Masukkan angka: "))
    hasil = 10 / angka
    print(f"Hasil: {hasil}")
except ValueError:
    print("Input bukan angka valid!")
except ZeroDivisionError:
    print("Tidak bisa dibagi dengan nol!")
```

### Multiple Exceptions:

```python
try:
    # Code yang mungkin error
    pass
except (ValueError, TypeError) as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Error tak terduga: {e}")
```

### Finally Block:

```python
try:
    file = open("data.txt", "r")
    # Process file
except FileNotFoundError:
    print("File tidak ditemukan!")
finally:
    # Selalu dijalankan
    if 'file' in locals():
        file.close()
```

### Else Block:

```python
try:
    angka = int(input("Masukkan angka: "))
except ValueError:
    print("Input tidak valid!")
else:
    # Dijalankan jika tidak ada exception
    print(f"Angka valid: {angka}")
```

## 🚨 Common Exceptions

```python
# ValueError - nilai tidak sesuai
try:
    int("abc")
except ValueError:
    print("Tidak bisa convert ke integer")

# TypeError - tipe data salah
try:
    "hello" + 5
except TypeError:
    print("Tidak bisa tambah string dengan integer")

# IndexError - index di luar range
try:
    lst = [1, 2, 3]
    print(lst[5])
except IndexError:
    print("Index di luar range")

# KeyError - key tidak ada di dictionary
try:
    data = {"nama": "Alice"}
    print(data["umur"])
except KeyError:
    print("Key tidak ditemukan")

# FileNotFoundError - file tidak ada
try:
    with open("file_tidak_ada.txt", "r") as f:
        pass
except FileNotFoundError:
    print("File tidak ditemukan")
```

## 🎯 Raising Exceptions

### Raise Custom Exceptions:

```python
def bagi(a, b):
    if b == 0:
        raise ValueError("Pembagi tidak boleh nol!")
    return a / b

try:
    hasil = bagi(10, 0)
except ValueError as e:
    print(e)
```

### Custom Exception Classes:

```python
class AgeError(Exception):
    """Exception untuk umur tidak valid"""
    pass

def check_age(age):
    if age < 0:
        raise AgeError("Umur tidak boleh negatif!")
    if age > 150:
        raise AgeError("Umur terlalu besar!")
    return True

try:
    check_age(-5)
except AgeError as e:
    print(f"Error: {e}")
```

## 💡 Best Practices

### 1. Specific Exception Handling:

```python
# ❌ Terlalu umum
try:
    # some code
    pass
except:
    print("Ada error")

# ✅ Specific
try:
    # some code
    pass
except ValueError:
    print("Nilai tidak valid")
except FileNotFoundError:
    print("File tidak ditemukan")
```

### 2. Logging Errors:

```python
import logging

try:
    # risky code
    pass
except Exception as e:
    logging.error(f"Error occurred: {e}")
```

---

**Lanjut ke:** [Modul 10 - Modules dan Packages](../10_modules_packages/)
