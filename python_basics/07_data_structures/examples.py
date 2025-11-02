"""
Modul 7: Contoh Data Structures
===============================

File ini berisi contoh-contoh penggunaan data structures dalam Python.
"""

print("=== MODUL 7: DATA STRUCTURES ===\n")

# 1. LISTS - MUTABLE SEQUENCES
print("1. LISTS - MUTABLE SEQUENCES")
print("-" * 28)

# Creating lists
fruits = ["apple", "banana", "orange"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True, [1, 2, 3]]
empty_list = []

print(f"Fruits: {fruits}")
print(f"Numbers: {numbers}")
print(f"Mixed: {mixed}")
print(f"Empty: {empty_list}")

# List operations
fruits.append("grape")  # Menambah di akhir
fruits.insert(1, "mango")  # Menambah di posisi tertentu
fruits.extend(["kiwi", "pear"])  # Menambah beberapa item

print(f"After modifications: {fruits}")

# Accessing elements
print(f"First fruit: {fruits[0]}")
print(f"Last fruit: {fruits[-1]}")
print(f"Slice [1:4]: {fruits[1:4]}")

# List methods
fruits_copy = fruits.copy()
count_apple = fruits.count("apple")
index_banana = fruits.index("banana")

print(f"Count of 'apple': {count_apple}")
print(f"Index of 'banana': {index_banana}")

# Removing elements
fruits.remove("apple")  # Remove by value
popped = fruits.pop()  # Remove last
del fruits[0]  # Remove by index

print(f"After removals: {fruits}")
print(f"Popped item: {popped}")

# 2. TUPLES - IMMUTABLE SEQUENCES
print("\n2. TUPLES - IMMUTABLE SEQUENCES")
print("-" * 31)

# Creating tuples
coordinates = (10, 20)
person = ("Alice", 25, "Engineer")
single_tuple = (42,)  # Note the comma
empty_tuple = ()

print(f"Coordinates: {coordinates}")
print(f"Person: {person}")
print(f"Single: {single_tuple}")
print(f"Empty: {empty_tuple}")

# Tuple unpacking
x, y = coordinates
name, age, job = person

print(f"x: {x}, y: {y}")
print(f"Name: {name}, Age: {age}, Job: {job}")

# Tuple methods
numbers_tuple = (1, 2, 3, 2, 4, 2, 5)
count_2 = numbers_tuple.count(2)
index_3 = numbers_tuple.index(3)

print(f"Count of 2: {count_2}")
print(f"Index of 3: {index_3}")

# Named tuples
from collections import namedtuple

Point = namedtuple('Point', ['x', 'y'])
Person = namedtuple('Person', ['name', 'age', 'city'])

p1 = Point(10, 20)
p2 = Person("Bob", 30, "Jakarta")

print(f"Point: {p1}, x={p1.x}, y={p1.y}")
print(f"Person: {p2}, name={p2.name}")

# 3. DICTIONARIES - KEY-VALUE PAIRS
print("\n3. DICTIONARIES - KEY-VALUE PAIRS")
print("-" * 33)

# Creating dictionaries
student = {
    "name": "Alice",
    "age": 20,
    "grade": "A",
    "subjects": ["Math", "Physics", "Chemistry"]
}

empty_dict = {}
dict_from_keys = dict.fromkeys(["a", "b", "c"], 0)

print(f"Student: {student}")
print(f"From keys: {dict_from_keys}")

# Accessing and modifying
print(f"Name: {student['name']}")
print(f"Age: {student.get('age', 'Unknown')}")
print(f"GPA: {student.get('gpa', 'Not set')}")

student["gpa"] = 3.8  # Add new key
student["age"] = 21   # Update existing key

print(f"Updated student: {student}")

# Dictionary methods
keys = list(student.keys())
values = list(student.values())
items = list(student.items())

print(f"Keys: {keys}")
print(f"Values: {values[:3]}...")  # Show first 3
print(f"Items: {items[:2]}...")    # Show first 2

# Dictionary operations
scores = {"Alice": 95, "Bob": 87, "Charlie": 92}
scores.update({"David": 88, "Eve": 96})

print(f"Scores: {scores}")
print(f"Highest score: {max(scores.values())}")
print(f"Average score: {sum(scores.values()) / len(scores):.1f}")

# 4. SETS - UNIQUE ELEMENTS
print("\n4. SETS - UNIQUE ELEMENTS")
print("-" * 25)

# Creating sets
colors = {"red", "green", "blue"}
numbers_set = {1, 2, 3, 4, 5}
from_list = set([1, 2, 2, 3, 3, 4])  # Duplicates removed
empty_set = set()

print(f"Colors: {colors}")
print(f"Numbers: {numbers_set}")
print(f"From list: {from_list}")

# Set operations
colors.add("yellow")
colors.update(["purple", "orange"])
colors.discard("green")  # Won't error if not found
# colors.remove("pink")  # Would error if not found

print(f"Modified colors: {colors}")

# Set mathematics
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

union = set_a | set_b  # or set_a.union(set_b)
intersection = set_a & set_b  # or set_a.intersection(set_b)
difference = set_a - set_b  # or set_a.difference(set_b)
symmetric_diff = set_a ^ set_b  # or set_a.symmetric_difference(set_b)

print(f"Set A: {set_a}")
print(f"Set B: {set_b}")
print(f"Union: {union}")
print(f"Intersection: {intersection}")
print(f"A - B: {difference}")
print(f"Symmetric difference: {symmetric_diff}")

# Set comparisons
subset = {1, 2, 3}
print(f"{subset} is subset of {set_a}: {subset.issubset(set_a)}")
print(f"{set_a} is superset of {subset}: {set_a.issuperset(subset)}")

# 5. LIST COMPREHENSIONS
print("\n5. LIST COMPREHENSIONS")
print("-" * 21)

# Basic list comprehensions
squares = [x**2 for x in range(1, 6)]
evens = [x for x in range(1, 11) if x % 2 == 0]
words = ["hello", "world", "python", "programming"]
lengths = [len(word) for word in words]

print(f"Squares: {squares}")
print(f"Evens: {evens}")
print(f"Word lengths: {lengths}")

# Nested list comprehensions
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [num for row in matrix for num in row]
transposed = [[row[i] for row in matrix] for i in range(len(matrix[0]))]

print(f"Original matrix: {matrix}")
print(f"Flattened: {flattened}")
print(f"Transposed: {transposed}")

# Conditional list comprehensions
numbers = range(1, 21)
categorized = ["even" if x % 2 == 0 else "odd" for x in numbers]
filtered = [x**2 if x % 2 == 0 else x**3 for x in range(1, 6)]

print(f"Categorized: {categorized[:10]}...")
print(f"Filtered: {filtered}")

# 6. DICTIONARY AND SET COMPREHENSIONS
print("\n6. DICTIONARY AND SET COMPREHENSIONS")
print("-" * 35)

# Dictionary comprehensions
squares_dict = {x: x**2 for x in range(1, 6)}
word_lengths = {word: len(word) for word in ["apple", "banana", "cherry"]}
filtered_dict = {k: v for k, v in squares_dict.items() if v > 10}

print(f"Squares dict: {squares_dict}")
print(f"Word lengths: {word_lengths}")
print(f"Filtered (>10): {filtered_dict}")

# Set comprehensions
unique_lengths = {len(word) for word in ["hello", "world", "hi", "python"]}
even_squares = {x**2 for x in range(1, 11) if x % 2 == 0}

print(f"Unique lengths: {unique_lengths}")
print(f"Even squares: {even_squares}")

# 7. ADVANCED DATA STRUCTURES
print("\n7. ADVANCED DATA STRUCTURES")
print("-" * 27)

# Defaultdict
from collections import defaultdict

# Group words by length
words = ["apple", "banana", "cherry", "date", "elderberry"]
grouped = defaultdict(list)

for word in words:
    grouped[len(word)].append(word)

print("Words grouped by length:")
for length, word_list in grouped.items():
    print(f"  {length}: {word_list}")

# Counter
from collections import Counter

text = "hello world hello python world hello"
word_count = Counter(text.split())
char_count = Counter(text.replace(" ", ""))

print(f"Word count: {word_count}")
print(f"Most common words: {word_count.most_common(2)}")
print(f"Character count: {char_count}")

# Deque (double-ended queue)
from collections import deque

dq = deque([1, 2, 3])
dq.appendleft(0)  # Add to left
dq.append(4)      # Add to right
left = dq.popleft()  # Remove from left
right = dq.pop()     # Remove from right

print(f"Deque operations: {dq}, removed: {left}, {right}")

# 8. NESTED DATA STRUCTURES
print("\n8. NESTED DATA STRUCTURES")
print("-" * 25)

# Complex nested structure
company = {
    "name": "Tech Corp",
    "employees": [
        {
            "id": 1,
            "name": "Alice",
            "department": "Engineering",
            "skills": ["Python", "JavaScript", "SQL"],
            "projects": {
                "current": "Web App",
                "completed": ["API", "Database"]
            }
        },
        {
            "id": 2,
            "name": "Bob",
            "department": "Design",
            "skills": ["Figma", "Photoshop", "CSS"],
            "projects": {
                "current": "UI Redesign",
                "completed": ["Logo", "Branding"]
            }
        }
    ],
    "departments": {
        "Engineering": {"budget": 100000, "head": "Alice"},
        "Design": {"budget": 50000, "head": "Bob"}
    }
}

print(f"Company: {company['name']}")
print(f"First employee: {company['employees'][0]['name']}")
print(f"Alice's skills: {company['employees'][0]['skills']}")
print(f"Engineering budget: {company['departments']['Engineering']['budget']}")

# Accessing nested data safely
def safe_get(data, keys, default=None):
    """Safely access nested dictionary keys"""
    for key in keys:
        if isinstance(data, dict) and key in data:
            data = data[key]
        else:
            return default
    return data

# Safe access examples
budget = safe_get(company, ["departments", "Engineering", "budget"])
missing = safe_get(company, ["departments", "Marketing", "budget"], "N/A")

print(f"Safe access - budget: {budget}")
print(f"Safe access - missing: {missing}")

# 9. DATA STRUCTURE OPERATIONS
print("\n9. DATA STRUCTURE OPERATIONS")
print("-" * 28)

# Sorting
students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78},
    {"name": "Diana", "grade": 95}
]

# Sort by grade
by_grade = sorted(students, key=lambda x: x["grade"], reverse=True)
# Sort by name
by_name = sorted(students, key=lambda x: x["name"])

print("Students sorted by grade (desc):")
for student in by_grade:
    print(f"  {student['name']}: {student['grade']}")

print("Students sorted by name:")
for student in by_name:
    print(f"  {student['name']}: {student['grade']}")

# Filtering and mapping
high_grades = list(filter(lambda x: x["grade"] >= 90, students))
names_only = list(map(lambda x: x["name"], students))

print(f"High grades: {[s['name'] for s in high_grades]}")
print(f"Names only: {names_only}")

# Grouping data
from itertools import groupby

# Group students by grade range
def grade_range(student):
    grade = student["grade"]
    if grade >= 90:
        return "A"
    elif grade >= 80:
        return "B"
    else:
        return "C"

sorted_students = sorted(students, key=grade_range)
grouped_by_grade = groupby(sorted_students, key=grade_range)

print("Students grouped by grade range:")
for grade_level, group in grouped_by_grade:
    students_in_grade = list(group)
    print(f"  Grade {grade_level}: {[s['name'] for s in students_in_grade]}")

# 10. PERFORMANCE CONSIDERATIONS
print("\n10. PERFORMANCE CONSIDERATIONS")
print("-" * 30)

import time

# List vs Set membership testing
large_list = list(range(10000))
large_set = set(range(10000))
target = 9999

# List search
start_time = time.time()
result_list = target in large_list
list_time = time.time() - start_time

# Set search
start_time = time.time()
result_set = target in large_set
set_time = time.time() - start_time

print(f"List search time: {list_time:.6f} seconds")
print(f"Set search time: {set_time:.6f} seconds")
print(f"Set is {list_time/set_time:.0f}x faster for membership testing")

# Dictionary vs List for lookups
student_list = [{"id": i, "name": f"Student{i}"} for i in range(1000)]
student_dict = {s["id"]: s for s in student_list}

# Find student by ID in list
start_time = time.time()
for student in student_list:
    if student["id"] == 999:
        found_in_list = student
        break
list_lookup_time = time.time() - start_time

# Find student by ID in dict
start_time = time.time()
found_in_dict = student_dict.get(999)
dict_lookup_time = time.time() - start_time

print(f"List lookup time: {list_lookup_time:.6f} seconds")
print(f"Dict lookup time: {dict_lookup_time:.6f} seconds")

# 11. PRACTICAL EXAMPLES
print("\n11. PRACTICAL EXAMPLES")
print("-" * 22)

# Inventory management system
inventory = {
    "electronics": {
        "laptop": {"price": 15000000, "stock": 5},
        "phone": {"price": 8000000, "stock": 10},
        "tablet": {"price": 5000000, "stock": 3}
    },
    "books": {
        "python_guide": {"price": 500000, "stock": 20},
        "data_science": {"price": 750000, "stock": 15}
    }
}

def search_product(inventory, product_name):
    """Search for a product across all categories"""
    for category, products in inventory.items():
        if product_name in products:
            return category, products[product_name]
    return None, None

def calculate_total_value(inventory):
    """Calculate total inventory value"""
    total = 0
    for category, products in inventory.items():
        for product, details in products.items():
            total += details["price"] * details["stock"]
    return total

# Test inventory functions
category, details = search_product(inventory, "laptop")
print(f"Laptop found in: {category}, details: {details}")

total_value = calculate_total_value(inventory)
print(f"Total inventory value: Rp{total_value:,}")

# Shopping cart system
cart = []

def add_to_cart(cart, item, quantity=1):
    """Add item to shopping cart"""
    for cart_item in cart:
        if cart_item["name"] == item["name"]:
            cart_item["quantity"] += quantity
            return cart
    
    cart.append({
        "name": item["name"],
        "price": item["price"],
        "quantity": quantity
    })
    return cart

def calculate_total(cart):
    """Calculate total cart value"""
    return sum(item["price"] * item["quantity"] for item in cart)

# Test shopping cart
laptop = {"name": "laptop", "price": 15000000}
phone = {"name": "phone", "price": 8000000}

add_to_cart(cart, laptop, 1)
add_to_cart(cart, phone, 2)
add_to_cart(cart, laptop, 1)  # Add another laptop

print(f"Shopping cart: {cart}")
print(f"Total: Rp{calculate_total(cart):,}")

print("\n" + "="*50)
print("✅ Contoh data structures selesai!")
print("Lanjutkan ke exercises.py untuk latihan.")
print("="*50)