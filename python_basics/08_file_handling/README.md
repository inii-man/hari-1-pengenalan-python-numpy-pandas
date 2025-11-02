# Modul 8: File Handling

## 🎯 Tujuan Pembelajaran

Setelah mempelajari modul ini, Anda akan:

- Dapat membaca dan menulis file
- Memahami berbagai mode file
- Dapat bekerja dengan CSV files
- Memahami best practices file handling

## 📖 Membaca File

### Basic File Reading:

```python
# Membuka dan membaca file
with open("data.txt", "r") as file:
    content = file.read()
    print(content)

# Membaca baris per baris
with open("data.txt", "r") as file:
    for line in file:
        print(line.strip())

# Membaca semua baris ke list
with open("data.txt", "r") as file:
    lines = file.readlines()
    print(lines)
```

## ✍️ Menulis File

### Basic File Writing:

```python
# Menulis ke file (overwrite)
with open("output.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("Python File Handling")

# Menambah ke file (append)
with open("output.txt", "a") as file:
    file.write("\nBaris baru")

# Menulis list ke file
data = ["Baris 1", "Baris 2", "Baris 3"]
with open("output.txt", "w") as file:
    for item in data:
        file.write(f"{item}\n")
```

## 📊 Working with CSV

### Reading CSV:

```python
import csv

# Membaca CSV
with open("data.csv", "r") as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        print(row)

# Membaca CSV dengan DictReader
with open("data.csv", "r") as file:
    csv_reader = csv.DictReader(file)
    for row in csv_reader:
        print(row["nama"], row["umur"])
```

### Writing CSV:

```python
import csv

# Menulis CSV
data = [
    ["Nama", "Umur", "Kota"],
    ["Alice", 25, "Jakarta"],
    ["Bob", 30, "Bandung"]
]

with open("output.csv", "w", newline="") as file:
    csv_writer = csv.writer(file)
    csv_writer.writerows(data)
```

## 🔧 File Modes

- `"r"` - Read (default)
- `"w"` - Write (overwrite)
- `"a"` - Append
- `"r+"` - Read and write
- `"b"` - Binary mode (rb, wb, ab)

## 🛡️ Error Handling

```python
try:
    with open("file.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File tidak ditemukan!")
except PermissionError:
    print("Tidak ada permission!")
```

---

**Lanjut ke:** [Modul 9 - Error Handling](../09_error_handling/)
