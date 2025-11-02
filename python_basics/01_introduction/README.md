# Modul 1: Pengenalan Python

## 🎯 Tujuan Pembelajaran

Setelah mempelajari modul ini, Anda akan:

- Memahami apa itu Python dan kegunaannya
- Mengetahui cara instalasi Python
- Dapat menjalankan program Python pertama
- Memahami dasar-dasar sintaks Python

## 📖 Apa itu Python?

Python adalah bahasa pemrograman tingkat tinggi yang:

- **Mudah dipelajari**: Sintaks yang sederhana dan mudah dibaca
- **Powerful**: Dapat digunakan untuk berbagai keperluan
- **Open Source**: Gratis dan dikembangkan oleh komunitas
- **Cross-platform**: Berjalan di Windows, Mac, Linux

### Kegunaan Python:

- Web Development (Django, Flask)
- Data Science & Machine Learning
- Automation & Scripting
- Desktop Applications
- Game Development

## 🛠️ Instalasi Python

### Windows:

1. Download dari [python.org](https://python.org)
2. Jalankan installer
3. Centang "Add Python to PATH"
4. Klik "Install Now"

### Mac:

```bash
# Menggunakan Homebrew
brew install python3
```

### Linux:

```bash
# Ubuntu/Debian
sudo apt-get install python3

# CentOS/RHEL
sudo yum install python3
```

### Verifikasi Instalasi:

```bash
python --version
# atau
python3 --version
```

## 💻 IDE dan Text Editor

### Untuk Pemula:

- **IDLE** (bawaan Python)
- **VS Code** dengan Python extension
- **PyCharm Community Edition**

### Untuk Advanced:

- PyCharm Professional
- Sublime Text
- Vim/Neovim

## 🚀 Program Pertama

### Menjalankan Python

#### 1. Interactive Mode (REPL):

```bash
python
>>> print("Hello, World!")
Hello, World!
>>> exit()
```

#### 2. Script Mode:

Buat file `hello.py`:

```python
print("Hello, World!")
```

Jalankan:

```bash
python hello.py
```

## 📝 Dasar Sintaks Python

### 1. Case Sensitive

```python
nama = "John"
Nama = "Jane"  # Berbeda dengan 'nama'
```

### 2. Indentation (Indentasi)

Python menggunakan indentasi untuk mengelompokkan kode:

```python
if True:
    print("Ini di dalam if")  # 4 spasi indentasi
    print("Ini juga di dalam if")
print("Ini di luar if")  # Tidak ada indentasi
```

### 3. Comments (Komentar)

```python
# Ini adalah komentar satu baris

"""
Ini adalah komentar
multi baris
"""

print("Hello")  # Komentar di akhir baris
```

### 4. Python Zen

```python
import this
# The Zen of Python akan ditampilkan
```

## 🎪 Python Interactive Shell

Python menyediakan shell interaktif yang berguna untuk:

- Testing kode cepat
- Eksperimen
- Calculator
- Learning

```python
>>> 2 + 3
5
>>> "Hello" + " World"
'Hello World'
>>> len("Python")
6
```

## 📚 Sumber Belajar Tambahan

- [Python Official Documentation](https://docs.python.org)
- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [Real Python](https://realpython.com)
- [Python.org Beginner's Guide](https://wiki.python.org/moin/BeginnersGuide)

## ✅ Checklist

Pastikan Anda sudah:

- [ ] Memahami apa itu Python
- [ ] Menginstall Python di komputer
- [ ] Dapat menjalankan Python interactive mode
- [ ] Membuat dan menjalankan file .py pertama
- [ ] Memahami konsep indentasi

---

**Lanjut ke:** [Modul 2 - Variables dan Data Types](../02_variables_datatypes/)
