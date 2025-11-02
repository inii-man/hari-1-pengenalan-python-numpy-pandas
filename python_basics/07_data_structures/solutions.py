"""
Modul 7: Solusi Data Structures
===============================

Solusi lengkap untuk latihan data structures dalam Python.
"""

print("=== SOLUSI MODUL 7: DATA STRUCTURES ===\n")

# SOLUSI 1: Lists Operations
print("SOLUSI 1: Lists Operations")
print("-" * 22)

def manage_shopping_list():
    """Mengelola shopping list dengan berbagai operasi"""
    # Buat shopping list kosong
    shopping_list = []
    
    # Tambahkan items
    shopping_list.extend(["bread", "milk", "eggs"])
    
    # Insert "butter" di posisi index 1
    shopping_list.insert(1, "butter")
    
    # Tambahkan beberapa items sekaligus
    shopping_list.extend(["cheese", "yogurt"])
    
    # Hapus "milk" dari list
    shopping_list.remove("milk")
    
    # Pop item terakhir dan simpan ke variable
    popped_item = shopping_list.pop()
    
    return shopping_list, popped_item

# Test function
final_list, popped = manage_shopping_list()
print(f"Final list: {final_list}")
print(f"Popped item: {popped}")
print(f"List operations completed successfully!")

# SOLUSI 2: Dictionary Operations
print("\nSOLUSI 2: Dictionary Operations")
print("-" * 27)

def create_student_database():
    """Membuat database mahasiswa"""
    # Buat dictionary dengan 3 mahasiswa
    students = {
        "S001": {
            "name": "Alice",
            "age": 20,
            "courses": ["Math", "Physics"]
        },
        "S002": {
            "name": "Bob", 
            "age": 21,
            "courses": ["Chemistry", "Biology"]
        },
        "S003": {
            "name": "Charlie",
            "age": 19,
            "courses": ["English", "History"]
        }
    }
    
    # Tambahkan student baru dengan ID "S004"
    students["S004"] = {
        "name": "Diana",
        "age": 22,
        "courses": ["Computer Science"]
    }
    
    # Update age dari student "S001"
    students["S001"]["age"] = 21
    
    # Tambahkan course "Mathematics" ke student "S002"
    students["S002"]["courses"].append("Mathematics")
    
    return students

def student_statistics(students):
    """Menghitung statistik mahasiswa"""
    # Hitung rata-rata umur
    total_age = sum(student["age"] for student in students.values())
    average_age = total_age / len(students)
    
    # Hitung total jumlah courses
    total_courses = sum(len(student["courses"]) for student in students.values())
    
    return average_age, total_courses

# Test functions
students = create_student_database()
print(f"Number of students: {len(students)}")
for student_id, info in students.items():
    print(f"  {student_id}: {info['name']}, {info['age']} years, {len(info['courses'])} courses")

avg_age, total_courses = student_statistics(students)
print(f"Average age: {avg_age:.1f}")
print(f"Total courses: {total_courses}")

# SOLUSI 3: Sets Operations
print("\nSOLUSI 3: Sets Operations")
print("-" * 21)

def analyze_user_interests():
    """Analisis minat pengguna menggunakan sets"""
    user_interests = {
        "Alice": {"programming", "reading", "gaming", "music"},
        "Bob": {"gaming", "sports", "music", "cooking"},
        "Charlie": {"reading", "cooking", "photography", "travel"},
        "Diana": {"programming", "photography", "music", "travel"}
    }
    
    # Temukan minat yang dimiliki semua pengguna
    all_users = list(user_interests.keys())
    common_interests = user_interests[all_users[0]]
    for user in all_users[1:]:
        common_interests = common_interests.intersection(user_interests[user])
    
    # Temukan semua minat unik
    all_interests = set()
    for interests in user_interests.values():
        all_interests = all_interests.union(interests)
    
    # Temukan minat yang hanya dimiliki Alice tapi tidak Bob
    alice_only = user_interests["Alice"] - user_interests["Bob"]
    
    # Temukan pasangan users yang memiliki minimal 2 minat yang sama
    similar_users = []
    users = list(user_interests.keys())
    for i in range(len(users)):
        for j in range(i + 1, len(users)):
            user1, user2 = users[i], users[j]
            common = user_interests[user1].intersection(user_interests[user2])
            if len(common) >= 2:
                similar_users.append((user1, user2, common))
    
    return {
        "common": common_interests,
        "all": all_interests,
        "alice_only": alice_only,
        "similar_pairs": similar_users
    }

# Test function
analysis = analyze_user_interests()
print(f"Common interests: {analysis['common']}")
print(f"All interests ({len(analysis['all'])}): {analysis['all']}")
print(f"Alice only: {analysis['alice_only']}")
print("Similar users:")
for user1, user2, common in analysis['similar_pairs']:
    print(f"  {user1} & {user2}: {common}")

# SOLUSI 4: List Comprehensions
print("\nSOLUSI 4: List Comprehensions")
print("-" * 25)

# List kuadrat dari 1-10 yang habis dibagi 3
squares_div_3 = [x**2 for x in range(1, 11) if x % 3 == 0]

# List kata-kata yang panjangnya > 5
words = ["python", "java", "javascript", "go", "rust", "kotlin", "swift"]
long_words = [word for word in words if len(word) > 5]

# List tuple (angka, kuadrat) untuk angka 1-5
number_square_pairs = [(x, x**2) for x in range(1, 6)]

# Flatten nested list
nested_numbers = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
flattened = [num for sublist in nested_numbers for num in sublist]

# Advanced comprehensions
matrix = [[i+j for j in range(3)] for i in range(0, 9, 3)]
transposed = [[row[i] for row in matrix] for i in range(len(matrix[0]))]

print(f"Squares div by 3: {squares_div_3}")
print(f"Long words: {long_words}")
print(f"Number-square pairs: {number_square_pairs}")
print(f"Flattened: {flattened}")
print(f"Matrix: {matrix}")
print(f"Transposed: {transposed}")

# SOLUSI 5: Advanced Collections
print("\nSOLUSI 5: Advanced Collections")
print("-" * 26)

from collections import defaultdict, Counter

def analyze_text(text):
    """Analisis teks menggunakan Counter dan defaultdict"""
    words = text.split()
    
    # Gunakan Counter untuk hitung frekuensi kata
    word_count = Counter(words)
    
    # Gunakan defaultdict untuk group kata berdasarkan panjang
    words_by_length = defaultdict(list)
    for word in words:
        words_by_length[len(word)].append(word)
    
    return word_count, words_by_length

def group_transactions():
    """Mengelompokkan transaksi"""
    transactions = [
        {"user": "Alice", "amount": 100, "category": "food"},
        {"user": "Bob", "amount": 50, "category": "transport"},
        {"user": "Alice", "amount": 200, "category": "shopping"},
        {"user": "Charlie", "amount": 75, "category": "food"},
        {"user": "Bob", "amount": 30, "category": "food"},
    ]
    
    # Group by user
    by_user = defaultdict(list)
    for transaction in transactions:
        by_user[transaction["user"]].append(transaction)
    
    # Group by category
    by_category = defaultdict(list)
    for transaction in transactions:
        by_category[transaction["category"]].append(transaction)
    
    return by_user, by_category

# Test functions
sample_text = "python is great python is powerful python programming is fun"
word_count, words_by_length = analyze_text(sample_text)
print(f"Word count: {word_count}")
print(f"Most common: {word_count.most_common(3)}")
print(f"Words by length: {dict(words_by_length)}")

by_user, by_category = group_transactions()
print(f"\nTransactions by user:")
for user, transactions in by_user.items():
    total = sum(t["amount"] for t in transactions)
    print(f"  {user}: {len(transactions)} transactions, total: ${total}")

print(f"Transactions by category:")
for category, transactions in by_category.items():
    total = sum(t["amount"] for t in transactions)
    print(f"  {category}: {len(transactions)} transactions, total: ${total}")

# SOLUSI 6: Nested Data Structures
print("\nSOLUSI 6: Nested Data Structures")
print("-" * 28)

def process_company_data():
    """Memproses data perusahaan yang kompleks"""
    company_data = {
        "departments": {
            "IT": {
                "employees": [
                    {"name": "Alice", "salary": 80000, "skills": ["Python", "SQL"]},
                    {"name": "Bob", "salary": 75000, "skills": ["Java", "MongoDB"]}
                ],
                "budget": 200000
            },
            "Marketing": {
                "employees": [
                    {"name": "Charlie", "salary": 60000, "skills": ["SEO", "Analytics"]},
                    {"name": "Diana", "salary": 65000, "skills": ["Design", "Content"]}
                ],
                "budget": 150000
            }
        }
    }
    
    # Hitung total salary
    total_salary = 0
    highest_paid = {"name": "", "salary": 0}
    all_skills = set()
    dept_salaries = {}
    
    for dept_name, dept_data in company_data["departments"].items():
        dept_total = 0
        dept_count = 0
        
        for employee in dept_data["employees"]:
            # Total salary
            total_salary += employee["salary"]
            dept_total += employee["salary"]
            dept_count += 1
            
            # Highest paid
            if employee["salary"] > highest_paid["salary"]:
                highest_paid = employee
            
            # All skills
            all_skills.update(employee["skills"])
        
        # Average salary per department
        dept_salaries[dept_name] = dept_total / dept_count if dept_count > 0 else 0
    
    return {
        "total_salary": total_salary,
        "highest_paid": highest_paid["name"],
        "all_skills": list(all_skills),
        "avg_salary_by_dept": dept_salaries
    }

# Test function
analysis = process_company_data()
print(f"Total salary: ${analysis['total_salary']:,}")
print(f"Highest paid: {analysis['highest_paid']}")
print(f"All skills: {analysis['all_skills']}")
print(f"Avg salary by dept:")
for dept, avg in analysis['avg_salary_by_dept'].items():
    print(f"  {dept}: ${avg:,.0f}")

# SOLUSI 7: Data Filtering and Sorting
print("\nSOLUSI 7: Data Filtering and Sorting")
print("-" * 32)

def process_products():
    """Filter dan sort data produk"""
    products = [
        {"name": "Laptop", "price": 15000000, "category": "Electronics", "rating": 4.5},
        {"name": "Book", "price": 150000, "category": "Education", "rating": 4.2},
        {"name": "Phone", "price": 8000000, "category": "Electronics", "rating": 4.7},
        {"name": "Desk", "price": 2000000, "category": "Furniture", "rating": 4.0},
        {"name": "Chair", "price": 1500000, "category": "Furniture", "rating": 4.3},
    ]
    
    # Filter produk dengan rating >= 4.3
    high_rated = [p for p in products if p["rating"] >= 4.3]
    
    # Filter Electronics dengan harga < 10jt
    affordable_electronics = [
        p for p in products 
        if p["category"] == "Electronics" and p["price"] < 10000000
    ]
    
    # Sort berdasarkan harga (ascending)
    by_price = sorted(products, key=lambda x: x["price"])
    
    # Sort berdasarkan rating (descending)
    by_rating = sorted(products, key=lambda x: x["rating"], reverse=True)
    
    # Group berdasarkan category
    by_category = {}
    for product in products:
        category = product["category"]
        if category not in by_category:
            by_category[category] = []
        by_category[category].append(product)
    
    return {
        "high_rated": high_rated,
        "affordable_electronics": affordable_electronics,
        "by_price": by_price,
        "by_rating": by_rating,
        "by_category": by_category
    }

# Test function
results = process_products()
print(f"High rated products: {[p['name'] for p in results['high_rated']]}")
print(f"Affordable electronics: {[p['name'] for p in results['affordable_electronics']]}")

# Fix nested f-string issues by using separate formatting
price_list = [f"{p['name']} (Rp{p['price']:,})" for p in results['by_price']]
rating_list = [f"{p['name']} ({p['rating']})" for p in results['by_rating']]

print(f"By price: {price_list}")
print(f"By rating: {rating_list}")
print(f"Categories: {list(results['by_category'].keys())}")

# SOLUSI 8: Performance Optimization
print("\nSOLUSI 8: Performance Optimization")
print("-" * 30)

def optimize_lookups():
    """Optimasi lookup dengan data structure yang tepat"""
    # Data original
    users_list = [(i, f"User{i}") for i in range(1, 1001)]
    
    # Convert ke dictionary untuk O(1) lookup
    users_dict = {user_id: name for user_id, name in users_list}
    
    # Buat set untuk O(1) membership testing
    user_ids_set = {user_id for user_id, _ in users_list}
    
    def find_user_by_id(user_id, use_dict=True):
        """Cari user berdasarkan ID"""
        if use_dict:
            # O(1) lookup dengan dictionary
            return users_dict.get(user_id, "User not found")
        else:
            # O(n) lookup dengan list
            for uid, name in users_list:
                if uid == user_id:
                    return name
            return "User not found"
    
    return users_dict, user_ids_set, find_user_by_id

# Test optimization
users_dict, user_ids_set, find_user = optimize_lookups()
print(f"Users dict size: {len(users_dict)}")
print(f"User IDs set size: {len(user_ids_set)}")

# Performance comparison
import time

# Test with dict
start = time.time()
for _ in range(1000):
    user = find_user(500, use_dict=True)
dict_time = time.time() - start

# Test with list
start = time.time()
for _ in range(1000):
    user = find_user(500, use_dict=False)
list_time = time.time() - start

print(f"Dictionary lookup: {dict_time:.4f}s")
print(f"List lookup: {list_time:.4f}s")
print(f"Dictionary is {list_time/dict_time:.1f}x faster")

# SOLUSI 9: Data Validation
print("\nSOLUSI 9: Data Validation")
print("-" * 21)

def validate_user_data(user_data):
    """Validasi data user"""
    errors = []
    
    # Validasi name
    if "name" not in user_data:
        errors.append("Name is required")
    elif not isinstance(user_data["name"], str) or not user_data["name"].strip():
        errors.append("Name must be a non-empty string")
    
    # Validasi email
    if "email" not in user_data:
        errors.append("Email is required")
    elif not isinstance(user_data["email"], str) or "@" not in user_data["email"]:
        errors.append("Email must be a valid email address")
    
    # Validasi age
    if "age" not in user_data:
        errors.append("Age is required")
    elif not isinstance(user_data["age"], int) or not (18 <= user_data["age"] <= 100):
        errors.append("Age must be an integer between 18 and 100")
    
    # Validasi skills (optional)
    if "skills" in user_data:
        if not isinstance(user_data["skills"], list):
            errors.append("Skills must be a list")
        elif not all(isinstance(skill, str) for skill in user_data["skills"]):
            errors.append("All skills must be strings")
    
    # Validasi address (optional)
    if "address" in user_data:
        if not isinstance(user_data["address"], dict):
            errors.append("Address must be a dictionary")
        elif "city" not in user_data["address"]:
            errors.append("Address must contain 'city' field")
    
    return len(errors) == 0, errors

def validate_product_data(product):
    """Validasi data product"""
    valid_categories = ["Electronics", "Books", "Clothing", "Home", "Sports"]
    errors = []
    
    # Validasi name
    if "name" not in product or not isinstance(product["name"], str) or not product["name"].strip():
        errors.append("Name is required and must be a non-empty string")
    
    # Validasi price
    if "price" not in product:
        errors.append("Price is required")
    elif not isinstance(product["price"], (int, float)) or product["price"] <= 0:
        errors.append("Price must be a positive number")
    
    # Validasi category
    if "category" not in product:
        errors.append("Category is required")
    elif product["category"] not in valid_categories:
        errors.append(f"Category must be one of: {valid_categories}")
    
    # Validasi tags (optional)
    if "tags" in product:
        if not isinstance(product["tags"], list):
            errors.append("Tags must be a list")
        elif not all(isinstance(tag, str) for tag in product["tags"]):
            errors.append("All tags must be strings")
    
    return len(errors) == 0, errors

# Test validation
test_users = [
    {"name": "Alice", "email": "alice@email.com", "age": 25},
    {"name": "", "email": "invalid-email", "age": 15},
    {"name": "Bob", "email": "bob@email.com", "age": 30, "skills": ["Python"], "address": {"city": "Jakarta"}}
]

print("User validation results:")
for i, user in enumerate(test_users):
    is_valid, errors = validate_user_data(user)
    print(f"  User {i+1}: {'✅ Valid' if is_valid else '❌ Invalid'}")
    if not is_valid:
        for error in errors:
            print(f"    - {error}")

test_products = [
    {"name": "Laptop", "price": 15000000, "category": "Electronics"},
    {"name": "", "price": -100, "category": "Invalid"},
]

print("\nProduct validation results:")
for i, product in enumerate(test_products):
    is_valid, errors = validate_product_data(product)
    print(f"  Product {i+1}: {'✅ Valid' if is_valid else '❌ Invalid'}")
    if not is_valid:
        for error in errors:
            print(f"    - {error}")

# SOLUSI 10: Practical Application
print("\nSOLUSI 10: Practical Application")
print("-" * 28)

class InventoryManager:
    """Sistem manajemen inventory"""
    
    def __init__(self):
        # Dictionary untuk menyimpan produk: {name: {category, price, stock}}
        self.inventory = {}
        # Set untuk tracking kategori
        self.categories = set()
        # Threshold untuk stock rendah
        self.low_stock_threshold = 5
    
    def add_product(self, name, category, price, stock):
        """Tambah produk ke inventory"""
        self.inventory[name] = {
            "category": category,
            "price": price,
            "stock": stock
        }
        self.categories.add(category)
        print(f"Added {name} to inventory")
    
    def update_stock(self, name, quantity):
        """Update stock produk"""
        if name in self.inventory:
            self.inventory[name]["stock"] += quantity
            action = "restocked" if quantity > 0 else "sold"
            print(f"{action.title()} {abs(quantity)} units of {name}")
        else:
            print(f"Product {name} not found in inventory")
    
    def get_low_stock_products(self):
        """Return list produk dengan stock rendah"""
        return [
            name for name, details in self.inventory.items()
            if details["stock"] <= self.low_stock_threshold
        ]
    
    def get_products_by_category(self, category):
        """Return list produk dalam category tertentu"""
        return [
            name for name, details in self.inventory.items()
            if details["category"] == category
        ]
    
    def calculate_total_value(self):
        """Hitung total nilai inventory"""
        return sum(
            details["price"] * details["stock"]
            for details in self.inventory.values()
        )
    
    def generate_report(self):
        """Generate laporan inventory"""
        print("="*40)
        print("INVENTORY REPORT")
        print("="*40)
        
        if not self.inventory:
            print("No products in inventory")
            return
        
        # Summary statistics
        total_products = len(self.inventory)
        total_value = self.calculate_total_value()
        low_stock = self.get_low_stock_products()
        
        print(f"Total Products: {total_products}")
        print(f"Total Categories: {len(self.categories)}")
        print(f"Total Value: Rp{total_value:,}")
        print(f"Low Stock Items: {len(low_stock)}")
        
        print("\nProducts by Category:")
        for category in sorted(self.categories):
            products = self.get_products_by_category(category)
            print(f"  {category}: {len(products)} products")
            for product in products:
                details = self.inventory[product]
                stock_status = "⚠️ LOW" if product in low_stock else "✅ OK"
                print(f"    - {product}: {details['stock']} units, "
                      f"Rp{details['price']:,} each {stock_status}")
        
        if low_stock:
            print(f"\n⚠️  LOW STOCK ALERT:")
            for product in low_stock:
                details = self.inventory[product]
                print(f"  - {product}: {details['stock']} units remaining")

# Test InventoryManager
print("Testing InventoryManager:")
inv = InventoryManager()

# Add products
inv.add_product("Laptop", "Electronics", 15000000, 3)
inv.add_product("Mouse", "Electronics", 500000, 20)
inv.add_product("Desk", "Furniture", 2000000, 2)
inv.add_product("Chair", "Furniture", 1500000, 8)
inv.add_product("Monitor", "Electronics", 3000000, 1)

# Update stock
inv.update_stock("Laptop", -1)  # Sell 1 laptop
inv.update_stock("Mouse", 5)    # Restock 5 mice
inv.update_stock("NonExistent", 1)  # Try invalid product

# Test queries
low_stock = inv.get_low_stock_products()
electronics = inv.get_products_by_category("Electronics")
total_value = inv.calculate_total_value()

print(f"\nLow stock products: {low_stock}")
print(f"Electronics: {electronics}")
print(f"Total inventory value: Rp{total_value:,}")

# Generate full report
inv.generate_report()

print("\n" + "="*50)
print("🎉 SEMUA SOLUSI DATA STRUCTURES SELESAI!")
print("\n📚 KONSEP YANG DIPELAJARI:")
print("✅ Lists: mutable sequences, methods, slicing")
print("✅ Tuples: immutable sequences, unpacking, named tuples")
print("✅ Dictionaries: key-value pairs, methods, nested access")
print("✅ Sets: unique elements, mathematical operations")
print("✅ List/Dict/Set comprehensions")
print("✅ Advanced collections: defaultdict, Counter, deque")
print("✅ Nested data structures dan safe access")
print("✅ Data filtering, sorting, dan grouping")
print("✅ Performance considerations")
print("✅ Data validation patterns")
print("✅ Practical applications: inventory management")
print("="*50)