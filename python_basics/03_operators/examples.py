"""
Modul 3: Contoh Operators
========================

File ini berisi contoh-contoh penggunaan operators dalam Python.
"""

print("=== MODUL 3: OPERATORS ===\n")

# 1. ARITHMETIC OPERATORS
print("1. ARITHMETIC OPERATORS")
print("-" * 24)

a = 15
b = 4

print(f"a = {a}, b = {b}")
print(f"a + b = {a + b}")    # 19
print(f"a - b = {a - b}")    # 11
print(f"a * b = {a * b}")    # 60
print(f"a / b = {a / b}")    # 3.75
print(f"a // b = {a // b}")  # 3 (floor division)
print(f"a % b = {a % b}")    # 3 (modulus)
print(f"a ** b = {a ** b}")  # 50625 (exponentiation)

# 2. COMPARISON OPERATORS
print("\n2. COMPARISON OPERATORS")
print("-" * 25)

x = 10
y = 20

print(f"x = {x}, y = {y}")
print(f"x == y: {x == y}")   # False
print(f"x != y: {x != y}")   # True
print(f"x > y: {x > y}")     # False
print(f"x < y: {x < y}")     # True
print(f"x >= y: {x >= y}")   # False
print(f"x <= y: {x <= y}")   # True

# Comparison chaining
print(f"10 < x < 20: {10 < x < 20}")  # False
print(f"5 < x < 15: {5 < x < 15}")    # True

# 3. LOGICAL OPERATORS
print("\n3. LOGICAL OPERATORS")
print("-" * 22)

p = True
q = False

print(f"p = {p}, q = {q}")
print(f"p and q: {p and q}")   # False
print(f"p or q: {p or q}")     # True
print(f"not p: {not p}")       # False
print(f"not q: {not q}")       # True

# Real world example
umur = 25
nilai = 85
print(f"\nUmur: {umur}, Nilai: {nilai}")
print(f"Dewasa dan lulus: {umur >= 18 and nilai >= 70}")

# 4. ASSIGNMENT OPERATORS
print("\n4. ASSIGNMENT OPERATORS")
print("-" * 25)

x = 10
print(f"Initial x: {x}")

x += 5   # x = x + 5
print(f"After x += 5: {x}")

x -= 3   # x = x - 3
print(f"After x -= 3: {x}")

x *= 2   # x = x * 2
print(f"After x *= 2: {x}")

x /= 4   # x = x / 4
print(f"After x /= 4: {x}")

x //= 2  # x = x // 2
print(f"After x //= 2: {x}")

x %= 3   # x = x % 3
print(f"After x %= 3: {x}")

x **= 2  # x = x ** 2
print(f"After x **= 2: {x}")

print("\n" + "="*50)
print("✅ Contoh operators selesai!")
print("Lanjutkan ke exercises.py untuk latihan.")
print("="*50)