"""
Modul 7: Latihan Data Structures
================================

Latihan untuk menguasai penggunaan data structures dalam Python.
"""

print("=== LATIHAN MODUL 7: DATA STRUCTURES ===\n")

# LATIHAN 1: Lists Operations
print("LATIHAN 1: Lists Operations")
print("-" * 23)
print("Kerjakan operasi-operasi list berikut:")

def manage_shopping_list():
    # TODO: Buat shopping list kosong
    shopping_list = []
    
    # TODO: Tambahkan items: "bread", "milk", "eggs"
    
    # TODO: Insert "butter" di posisi index 1
    
    # TODO: Tambahkan beberapa items sekaligus: ["cheese", "yogurt"]
    
    # TODO: Hapus "milk" dari list
    
    # TODO: Pop item terakhir dan simpan ke variable
    
    # TODO: Return shopping_list dan popped_item
    pass

# Test function
try:
    final_list, popped = manage_shopping_list()
    print(f"Final list: {final_list}")
    print(f"Popped item: {popped}")
except:
    print("❌ Belum implementasi manage_shopping_list")

# LATIHAN 2: Dictionary Operations
print("\nLATIHAN 2: Dictionary Operations")
print("-" * 28)
print("Buat sistem manajemen mahasiswa:")

def create_student_database():
    # TODO: Buat dictionary dengan 3 mahasiswa
    # Format: {"student_id": {"name": "...", "age": ..., "courses": [...]}}
    students = {}
    
    # TODO: Tambahkan student baru dengan ID "S004"
    
    # TODO: Update age dari student "S001" 
    
    # TODO: Tambahkan course "Mathematics" ke student "S002"
    
    # TODO: Return students dictionary
    pass

def student_statistics(students):
    # TODO: Hitung rata-rata umur
    # TODO: Hitung total jumlah courses yang diambil semua mahasiswa
    # TODO: Return (average_age, total_courses)
    pass

# Test functions
try:
    students = create_student_database()
    print(f"Students: {students}")
    
    avg_age, total_courses = student_statistics(students)
    print(f"Average age: {avg_age}")
    print(f"Total courses: {total_courses}")
except:
    print("❌ Belum implementasi student functions")

# LATIHAN 3: Sets Operations
print("\nLATIHAN 3: Sets Operations")
print("-" * 22)
print("Gunakan sets untuk analisis data:")

def analyze_user_interests():
    # Data pengguna dan minat mereka
    user_interests = {
        "Alice": {"programming", "reading", "gaming", "music"},
        "Bob": {"gaming", "sports", "music", "cooking"},
        "Charlie": {"reading", "cooking", "photography", "travel"},
        "Diana": {"programming", "photography", "music", "travel"}
    }
    
    # TODO: Temukan minat yang dimiliki semua pengguna (intersection)
    common_interests = set()
    
    # TODO: Temukan semua minat unik (union)
    all_interests = set()
    
    # TODO: Temukan minat yang hanya dimiliki Alice tapi tidak Bob
    alice_only = set()
    
    # TODO: Temukan pasangan users yang memiliki minimal 2 minat yang sama
    similar_users = []
    
    # TODO: Return hasil analisis
    return {
        "common": common_interests,
        "all": all_interests,
        "alice_only": alice_only,
        "similar_pairs": similar_users
    }

# Test function
try:
    analysis = analyze_user_interests()
    print(f"Common interests: {analysis['common']}")
    print(f"All interests: {analysis['all']}")
    print(f"Alice only: {analysis['alice_only']}")
    print(f"Similar users: {analysis['similar_pairs']}")
except:
    print("❌ Belum implementasi analyze_user_interests")

# LATIHAN 4: List Comprehensions
print("\nLATIHAN 4: List Comprehensions")
print("-" * 26)
print("Buat list comprehensions untuk:")

# TODO: Buat list kuadrat dari 1-10 yang habis dibagi 3
squares_div_3 = []

# TODO: Buat list kata-kata yang panjangnya > 5 dari list di bawah
words = ["python", "java", "javascript", "go", "rust", "kotlin", "swift"]
long_words = []

# TODO: Buat list tuple (angka, kuadrat) untuk angka 1-5
number_square_pairs = []

# TODO: Flatten nested list berikut
nested_numbers = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
flattened = []

# Test comprehensions
try:
    print(f"Squares div by 3: {squares_div_3}")
    print(f"Long words: {long_words}")
    print(f"Number-square pairs: {number_square_pairs}")
    print(f"Flattened: {flattened}")
except:
    print("❌ Belum implementasi list comprehensions")

# LATIHAN 5: Advanced Collections
print("\nLATIHAN 5: Advanced Collections")
print("-" * 27)
print("Gunakan collections module:")

from collections import defaultdict, Counter

def analyze_text(text):
    # TODO: Gunakan Counter untuk hitung frekuensi kata
    word_count = None
    
    # TODO: Gunakan defaultdict untuk group kata berdasarkan panjang
    words_by_length = defaultdict(list)
    
    # TODO: Return word_count dan words_by_length
    pass

def group_transactions():
    transactions = [
        {"user": "Alice", "amount": 100, "category": "food"},
        {"user": "Bob", "amount": 50, "category": "transport"},
        {"user": "Alice", "amount": 200, "category": "shopping"},
        {"user": "Charlie", "amount": 75, "category": "food"},
        {"user": "Bob", "amount": 30, "category": "food"},
    ]
    
    # TODO: Group transactions by user menggunakan defaultdict
    by_user = defaultdict(list)
    
    # TODO: Group transactions by category menggunakan defaultdict
    by_category = defaultdict(list)
    
    # TODO: Return grouped data
    pass

# Test functions
sample_text = "python is great python is powerful python programming is fun"
try:
    word_count, words_by_length = analyze_text(sample_text)
    print(f"Word count: {word_count}")
    print(f"Words by length: {dict(words_by_length)}")
    
    by_user, by_category = group_transactions()
    print(f"By user: {dict(by_user)}")
    print(f"By category: {dict(by_category)}")
except:
    print("❌ Belum implementasi advanced collections")

# LATIHAN 6: Nested Data Structures
print("\nLATIHAN 6: Nested Data Structures")
print("-" * 29)
print("Bekerja dengan data kompleks:")

def process_company_data():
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
    
    # TODO: Hitung total salary untuk semua karyawan
    total_salary = 0
    
    # TODO: Temukan karyawan dengan salary tertinggi
    highest_paid = None
    
    # TODO: Buat list semua skills unik
    all_skills = set()
    
    # TODO: Hitung rata-rata salary per department
    avg_salary_by_dept = {}
    
    # TODO: Return hasil analisis
    return {
        "total_salary": total_salary,
        "highest_paid": highest_paid,
        "all_skills": list(all_skills),
        "avg_salary_by_dept": avg_salary_by_dept
    }

# Test function
try:
    analysis = process_company_data()
    print(f"Total salary: ${analysis['total_salary']:,}")
    print(f"Highest paid: {analysis['highest_paid']}")
    print(f"All skills: {analysis['all_skills']}")
    print(f"Avg salary by dept: {analysis['avg_salary_by_dept']}")
except:
    print("❌ Belum implementasi process_company_data")

# LATIHAN 7: Data Filtering and Sorting
print("\nLATIHAN 7: Data Filtering and Sorting")
print("-" * 33)
print("Filter dan sort data:")

def process_products():
    products = [
        {"name": "Laptop", "price": 15000000, "category": "Electronics", "rating": 4.5},
        {"name": "Book", "price": 150000, "category": "Education", "rating": 4.2},
        {"name": "Phone", "price": 8000000, "category": "Electronics", "rating": 4.7},
        {"name": "Desk", "price": 2000000, "category": "Furniture", "rating": 4.0},
        {"name": "Chair", "price": 1500000, "category": "Furniture", "rating": 4.3},
    ]
    
    # TODO: Filter produk dengan rating >= 4.3
    high_rated = []
    
    # TODO: Filter produk Electronics dengan harga < 10jt
    affordable_electronics = []
    
    # TODO: Sort produk berdasarkan harga (ascending)
    by_price = []
    
    # TODO: Sort produk berdasarkan rating (descending)
    by_rating = []
    
    # TODO: Group produk berdasarkan category
    by_category = {}
    
    # TODO: Return hasil
    return {
        "high_rated": high_rated,
        "affordable_electronics": affordable_electronics,
        "by_price": by_price,
        "by_rating": by_rating,
        "by_category": by_category
    }

# Test function
try:
    results = process_products()
    print(f"High rated: {[p['name'] for p in results['high_rated']]}")
    print(f"Affordable electronics: {[p['name'] for p in results['affordable_electronics']]}")
    print(f"By price: {[p['name'] for p in results['by_price']]}")
    print(f"By rating: {[p['name'] for p in results['by_rating']]}")
    print(f"Categories: {list(results['by_category'].keys())}")
except:
    print("❌ Belum implementasi process_products")

# LATIHAN 8: Performance Optimization
print("\nLATIHAN 8: Performance Optimization")
print("-" * 31)
print("Optimasi performance dengan data structure yang tepat:")

def optimize_lookups():
    # Data: list of user IDs dan names
    users_list = [(i, f"User{i}") for i in range(1, 1001)]
    
    # TODO: Convert ke dictionary untuk lookup yang cepat
    users_dict = {}
    
    # TODO: Buat set dari user IDs untuk membership testing
    user_ids_set = set()
    
    # TODO: Test function untuk cari user by ID
    def find_user_by_id(user_id, use_dict=True):
        # TODO: Implementasi pencarian
        # Jika use_dict=True, gunakan dict
        # Jika use_dict=False, gunakan list (untuk comparison)
        pass
    
    # TODO: Return optimized structures
    return users_dict, user_ids_set, find_user_by_id

# Test optimization
try:
    users_dict, user_ids_set, find_user = optimize_lookups()
    print(f"Users dict size: {len(users_dict)}")
    print(f"User IDs set size: {len(user_ids_set)}")
    
    # Test lookup
    user = find_user(500)
    print(f"Found user: {user}")
except:
    print("❌ Belum implementasi optimize_lookups")

# LATIHAN 9: Data Validation
print("\nLATIHAN 9: Data Validation")
print("-" * 22)
print("Validasi struktur data:")

def validate_user_data(user_data):
    """
    Validasi data user dengan struktur:
    {
        "name": str (required, non-empty),
        "email": str (required, contains @),
        "age": int (required, 18-100),
        "skills": list (optional),
        "address": dict (optional, must have "city" if present)
    }
    """
    errors = []
    
    # TODO: Validasi name
    
    # TODO: Validasi email
    
    # TODO: Validasi age
    
    # TODO: Validasi skills (jika ada)
    
    # TODO: Validasi address (jika ada)
    
    # TODO: Return True jika valid, False dan list errors jika tidak
    pass

def validate_product_data(product):
    """
    Validasi data product dengan struktur:
    {
        "name": str (required),
        "price": float (required, > 0),
        "category": str (required, dari list tertentu),
        "tags": list (optional, semua string)
    }
    """
    valid_categories = ["Electronics", "Books", "Clothing", "Home", "Sports"]
    errors = []
    
    # TODO: Implementasi validasi
    
    return len(errors) == 0, errors

# Test validation
test_users = [
    {"name": "Alice", "email": "alice@email.com", "age": 25},
    {"name": "", "email": "invalid-email", "age": 15},
    {"name": "Bob", "email": "bob@email.com", "age": 30, "skills": ["Python"], "address": {"city": "Jakarta"}}
]

print("User validation results:")
for i, user in enumerate(test_users):
    try:
        is_valid, errors = validate_user_data(user)
        print(f"  User {i+1}: {'Valid' if is_valid else 'Invalid'}")
        if not is_valid:
            print(f"    Errors: {errors}")
    except:
        print(f"  User {i+1}: ❌ Belum implementasi")

# LATIHAN 10: Practical Application
print("\nLATIHAN 10: Practical Application")
print("-" * 29)
print("Buat sistem inventory management:")

class InventoryManager:
    def __init__(self):
        # TODO: Initialize inventory structure
        self.inventory = {}
        self.categories = set()
        self.low_stock_threshold = 5
    
    def add_product(self, name, category, price, stock):
        # TODO: Tambah produk ke inventory
        pass
    
    def update_stock(self, name, quantity):
        # TODO: Update stock produk (bisa + atau -)
        pass
    
    def get_low_stock_products(self):
        # TODO: Return list produk dengan stock rendah
        pass
    
    def get_products_by_category(self, category):
        # TODO: Return list produk dalam category tertentu
        pass
    
    def calculate_total_value(self):
        # TODO: Hitung total nilai inventory
        pass
    
    def generate_report(self):
        # TODO: Generate laporan inventory
        pass

# Test InventoryManager
try:
    inv = InventoryManager()
    
    # Add products
    inv.add_product("Laptop", "Electronics", 15000000, 3)
    inv.add_product("Mouse", "Electronics", 500000, 20)
    inv.add_product("Desk", "Furniture", 2000000, 2)
    
    # Update stock
    inv.update_stock("Laptop", -1)  # Sell 1 laptop
    
    # Generate reports
    low_stock = inv.get_low_stock_products()
    electronics = inv.get_products_by_category("Electronics")
    total_value = inv.calculate_total_value()
    
    print(f"Low stock products: {low_stock}")
    print(f"Electronics: {electronics}")
    print(f"Total value: Rp{total_value:,}")
    
    print("\nInventory Report:")
    inv.generate_report()
    
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "="*50)
print("📝 TUGAS LATIHAN:")
print("1. Lengkapi semua function yang bertanda TODO")
print("2. Test setiap function dengan berbagai input")
print("3. Perhatikan efficiency dari data structure yang dipilih")
print("4. Implementasi error handling untuk edge cases")
print("5. Cek solutions.py untuk pembahasan")
print("="*50)