# 🛠️ Quick Reference - Python Basics Cheat Sheet

## 📚 Variables & Data Types

```python
# Variables
nama = "John"           # String
umur = 25              # Integer
tinggi = 175.5         # Float
is_student = True      # Boolean
data = None            # None

# Type checking
print(type(nama))      # <class 'str'>
```

## 🧮 Operators

```python
# Arithmetic
a + b    # Addition
a - b    # Subtraction
a * b    # Multiplication
a / b    # Division (float)
a // b   # Floor division
a % b    # Modulus
a ** b   # Exponentiation

# Comparison
a == b   # Equal
a != b   # Not equal
a > b    # Greater than
a < b    # Less than
a >= b   # Greater or equal
a <= b   # Less or equal

# Logical
and, or, not
```

## 🔀 Control Structures

```python
# If statement
if condition:
    # code
elif another_condition:
    # code
else:
    # code

# Ternary
result = value_if_true if condition else value_if_false
```

## 🔄 Loops

```python
# For loop
for i in range(5):           # 0,1,2,3,4
for i in range(1, 6):        # 1,2,3,4,5
for i in range(0, 10, 2):    # 0,2,4,6,8
for item in list:            # Iterate list
for i, item in enumerate(list):  # With index

# While loop
while condition:
    # code

# Loop control
break     # Exit loop
continue  # Skip iteration
pass      # Do nothing
```

## 🔧 Functions

```python
# Basic function
def function_name(parameter):
    """Docstring"""
    return value

# Default parameters
def greet(name, title="Mr."):
    return f"Hello, {title} {name}"

# Variable arguments
def sum_all(*args):
    return sum(args)

def info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Lambda
square = lambda x: x ** 2
```

## 📋 Data Structures

```python
# List (mutable, ordered)
my_list = [1, 2, 3]
my_list.append(4)        # Add item
my_list.remove(2)        # Remove item
my_list[0]               # Access by index

# Tuple (immutable, ordered)
my_tuple = (1, 2, 3)
x, y, z = my_tuple       # Unpacking

# Dictionary (mutable, key-value)
my_dict = {"key": "value", "age": 25}
my_dict["key"]           # Access value
my_dict.keys()           # Get keys
my_dict.values()         # Get values
my_dict.items()          # Get key-value pairs

# Set (mutable, unique values)
my_set = {1, 2, 3}
my_set.add(4)            # Add item
my_set.remove(1)         # Remove item
```

## 🧵 String Methods

```python
text = "Hello World"
text.upper()             # HELLO WORLD
text.lower()             # hello world
text.title()             # Hello World
text.replace("Hello", "Hi")  # Hi World
text.split()             # ['Hello', 'World']
text.strip()             # Remove whitespace
text.find("World")       # Find substring
len(text)                # Length
```

## 📁 File Handling

```python
# Reading file
with open("file.txt", "r") as f:
    content = f.read()       # Read all
    lines = f.readlines()    # Read lines

# Writing file
with open("file.txt", "w") as f:
    f.write("Hello World")

# CSV
import csv
with open("data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
```

## 🛡️ Error Handling

```python
try:
    # Risky code
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError as e:
    print(f"Value error: {e}")
except Exception as e:
    print(f"General error: {e}")
else:
    print("No errors occurred")
finally:
    print("Always executed")
```

## 📦 Modules & Imports

```python
# Import module
import math
print(math.pi)

# Import specific
from math import pi, sqrt
print(pi)

# Import with alias
import numpy as np

# Standard library examples
import os           # Operating system
import sys          # System specific
import datetime     # Date and time
import random       # Random numbers
import json         # JSON handling
```

## 📊 List Comprehensions

```python
# Basic list comprehension
squares = [x**2 for x in range(5)]

# With condition
evens = [x for x in range(10) if x % 2 == 0]

# Nested
matrix = [[i*j for j in range(3)] for i in range(3)]

# Dictionary comprehension
square_dict = {x: x**2 for x in range(5)}

# Set comprehension
unique = {x for x in [1,1,2,2,3,3]}
```

## 🔍 Built-in Functions

```python
# Type conversion
int("123")           # String to int
float("12.5")        # String to float
str(123)             # Number to string
bool(1)              # To boolean

# Math
abs(-5)              # Absolute value
max(1,2,3)           # Maximum
min(1,2,3)           # Minimum
sum([1,2,3])         # Sum of sequence
round(3.14159, 2)    # Round to 2 decimals

# Sequence
len([1,2,3])         # Length
sorted([3,1,2])      # Sort (returns new)
reversed([1,2,3])    # Reverse
enumerate([a,b,c])   # Index and value
zip([1,2], [a,b])    # Combine sequences

# Type checking
type(obj)            # Get type
isinstance(obj, int) # Check type
```

## 💡 Common Patterns

```python
# Swap variables
a, b = b, a

# Multiple assignment
x, y, z = 1, 2, 3

# Check if empty
if not my_list:      # Empty list is False
    print("List is empty")

# Default dictionary value
value = my_dict.get("key", "default")

# String formatting
name, age = "John", 25
print(f"Hello {name}, you are {age}")
print("Hello {}, you are {}".format(name, age))
print("Hello %s, you are %d" % (name, age))
```

## 🎯 Best Practices

```python
# Use descriptive names
student_name = "John"    # ✅ Good
x = "John"               # ❌ Bad

# Constants in UPPER_CASE
PI = 3.14159
MAX_USERS = 100

# Use list comprehensions when appropriate
squares = [x**2 for x in range(5)]   # ✅ Pythonic
squares = []                         # ❌ Less pythonic
for x in range(5):
    squares.append(x**2)

# Use with statement for files
with open("file.txt") as f:          # ✅ Auto closes
    content = f.read()

# Use enumerate instead of range(len())
for i, item in enumerate(items):     # ✅ Pythonic
for i in range(len(items)):          # ❌ Less pythonic
    item = items[i]
```

---

**💡 Remember: This is your quick reference. Keep it handy while coding!**
