# Modul 10: Modules dan Packages

## 🎯 Tujuan Pembelajaran

Setelah mempelajari modul ini, Anda akan:

- Memahami konsep modules dan packages
- Dapat mengimpor dan menggunakan modules
- Mengetahui Python Standard Library
- Dapat membuat modules sendiri

## 📦 Apa itu Modules?

Module adalah file Python yang berisi definisi dan statements. Module memungkinkan kita:

- Mengorganisir kode
- Reuse kode
- Membagi program besar menjadi file-file kecil

## 📥 Import Statements

### Basic Import:

```python
import math

print(math.pi)        # 3.141592653589793
print(math.sqrt(16))  # 4.0
```

### Import Specific Functions:

```python
from math import pi, sqrt, cos

print(pi)       # 3.141592653589793
print(sqrt(25)) # 5.0
print(cos(0))   # 1.0
```

### Import with Alias:

```python
import math as m
import numpy as np  # Common convention

print(m.pi)
```

### Import All (tidak direkomendasikan):

```python
from math import *  # Import semua
```

## 🏗️ Membuat Module Sendiri

### File: `calculator.py`

```python
"""Module kalkulator sederhana"""

def tambah(a, b):
    """Menambahkan dua angka"""
    return a + b

def kurang(a, b):
    """Mengurangkan dua angka"""
    return a - b

def kali(a, b):
    """Mengalikan dua angka"""
    return a * b

def bagi(a, b):
    """Membagi dua angka"""
    if b != 0:
        return a / b
    else:
        raise ValueError("Tidak bisa dibagi nol!")

PI = 3.14159

if __name__ == "__main__":
    # Code ini hanya jalan jika file dijalankan langsung
    print("Testing calculator module")
    print(f"5 + 3 = {tambah(5, 3)}")
```

### Menggunakan Module:

```python
# File: main.py
import calculator

hasil = calculator.tambah(10, 5)
print(hasil)  # 15

from calculator import tambah, PI
print(tambah(7, 3))  # 10
print(PI)           # 3.14159
```

## 📚 Python Standard Library

### Os Module:

```python
import os

print(os.getcwd())          # Current directory
print(os.listdir('.'))      # List files
os.mkdir('new_folder')      # Create directory
```

### Datetime Module:

```python
from datetime import datetime, date

now = datetime.now()
print(now)

today = date.today()
print(today)
```

### Random Module:

```python
import random

print(random.randint(1, 10))    # Random integer
print(random.choice([1,2,3,4])) # Random choice
print(random.random())          # Random float 0-1
```

### JSON Module:

```python
import json

# Python dict to JSON
data = {"nama": "Alice", "umur": 25}
json_string = json.dumps(data)

# JSON to Python dict
python_dict = json.loads(json_string)
```

## 📁 Packages

Package adalah direktori yang berisi multiple modules:

```
mypackage/
    __init__.py
    module1.py
    module2.py
    subpackage/
        __init__.py
        module3.py
```

### Menggunakan Package:

```python
from mypackage import module1
from mypackage.subpackage import module3

import mypackage.module2 as mod2
```

## 🔍 Module Search Path

Python mencari module di:

1. Current directory
2. PYTHONPATH environment variable
3. Standard library directories
4. Site-packages directory

```python
import sys
print(sys.path)  # Menampilkan module search path
```

## 💡 Best Practices

### 1. Gunakan `if __name__ == "__main__"`:

```python
def main_function():
    print("Main program")

if __name__ == "__main__":
    main_function()
```

### 2. Import di atas file:

```python
# ✅ Good
import os
import sys
from datetime import datetime

def my_function():
    pass
```

### 3. Gunakan alias untuk nama panjang:

```python
import very_long_module_name as vlmn
```

### 4. Organize imports:

```python
# Standard library imports
import os
import sys

# Third-party imports
import numpy as np
import pandas as pd

# Local imports
from mymodule import myfunction
```

## 🎯 Contoh Praktis

### Package struktur untuk project:

```
project/
    main.py
    utils/
        __init__.py
        file_handler.py
        calculator.py
    data/
        input.txt
        output.txt
```

### `utils/calculator.py`:

```python
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b
```

### `utils/__init__.py`:

```python
from .calculator import add, multiply
```

### `main.py`:

```python
from utils import add, multiply

result = add(5, 3)
print(result)
```

---

**🎉 Selamat! Anda telah menyelesaikan semua modul Python Basics!**

## 🚀 Langkah Selanjutnya

Setelah menguasai dasar-dasar Python, Anda bisa lanjut ke:

- **Object-Oriented Programming (OOP)**
- **Web Development** dengan Flask/Django
- **Data Science** dengan Pandas/NumPy
- **Machine Learning** dengan Scikit-learn
- **Automation** dan Scripting
