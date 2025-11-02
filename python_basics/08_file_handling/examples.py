"""
Modul 8: Contoh File Handling
=============================

File ini berisi contoh-contoh file handling dalam Python.
"""

print("=== MODUL 8: FILE HANDLING ===\n")

import os
import json
import csv
from pathlib import Path

# 1. BASIC FILE OPERATIONS
print("1. BASIC FILE OPERATIONS")
print("-" * 24)

# Membuat file untuk latihan
sample_text = """Belajar Python File Handling
Ini adalah contoh file teks.
Kita akan belajar:
1. Membaca file
2. Menulis file
3. Menghapus file
4. Bekerja dengan format file berbeda

Python sangat powerful untuk file handling!"""

# Write to file
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write(sample_text)

print("✅ File 'sample.txt' berhasil dibuat")

# Read entire file
print("\n📖 Membaca seluruh file:")
with open("sample.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)

# Read line by line
print("\n📖 Membaca baris per baris:")
with open("sample.txt", "r", encoding="utf-8") as file:
    line_number = 1
    for line in file:
        print(f"Baris {line_number}: {line.strip()}")
        line_number += 1

# Read into list
print("\n📖 Membaca ke dalam list:")
with open("sample.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
    print(f"Total baris: {len(lines)}")
    print(f"Baris pertama: {lines[0].strip()}")

# 2. FILE MODES
print("\n2. FILE MODES")
print("-" * 13)

# Append mode
print("📝 Menambah teks ke file (append):")
with open("sample.txt", "a", encoding="utf-8") as file:
    file.write("\n\nTeks ini ditambahkan dengan mode 'a'.")
    file.write("\nPython file handling is awesome!")

# Read updated file
with open("sample.txt", "r", encoding="utf-8") as file:
    updated_content = file.read()
    print("Updated content:")
    print(updated_content[-100:])  # Show last 100 characters

# Write mode (overwrites)
print("\n📝 Menulis ulang file (write mode):")
new_content = """File ini telah ditulis ulang.
Mode 'w' akan menghapus content lama.
Ini adalah content baru."""

with open("overwrite_test.txt", "w", encoding="utf-8") as file:
    file.write(new_content)

print("✅ File 'overwrite_test.txt' berhasil dibuat dengan content baru")

# 3. ERROR HANDLING WITH FILES
print("\n3. ERROR HANDLING WITH FILES")
print("-" * 28)

def safe_read_file(filename):
    """Safely read file with error handling"""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return f"❌ File '{filename}' tidak ditemukan"
    except PermissionError:
        return f"❌ Tidak ada permission untuk membaca '{filename}'"
    except UnicodeDecodeError:
        return f"❌ Error encoding saat membaca '{filename}'"
    except Exception as e:
        return f"❌ Error tidak terduga: {e}"

# Test error handling
print("Testing error handling:")
print(f"File yang ada: {safe_read_file('sample.txt')[:50]}...")
print(f"File yang tidak ada: {safe_read_file('nonexistent.txt')}")

# 4. WORKING WITH PATHLIB
print("\n4. WORKING WITH PATHLIB")
print("-" * 23)

# Create directories
data_dir = Path("data")
data_dir.mkdir(exist_ok=True)

logs_dir = Path("logs") 
logs_dir.mkdir(exist_ok=True)

print(f"✅ Directory '{data_dir}' dibuat")
print(f"✅ Directory '{logs_dir}' dibuat")

# Path operations
file_path = data_dir / "user_data.txt"
log_path = logs_dir / "app.log"

print(f"File path: {file_path}")
print(f"Log path: {log_path}")
print(f"File exists: {file_path.exists()}")
print(f"Parent directory: {file_path.parent}")
print(f"File name: {file_path.name}")
print(f"File suffix: {file_path.suffix}")

# Create files using pathlib
file_path.write_text("User data file content", encoding="utf-8")
log_path.write_text("2024-01-01 10:00:00 - Application started", encoding="utf-8")

print(f"✅ Files created using pathlib")

# List directory contents
print(f"\nContents of current directory:")
for item in Path(".").iterdir():
    if item.is_file():
        print(f"  📄 {item.name} ({item.stat().st_size} bytes)")
    elif item.is_dir():
        print(f"  📁 {item.name}/")

# 5. CSV FILE HANDLING
print("\n5. CSV FILE HANDLING")
print("-" * 20)

# Create sample CSV data
students_data = [
    ["Name", "Age", "Grade", "Subject"],
    ["Alice", 20, 85, "Mathematics"],
    ["Bob", 21, 92, "Physics"],
    ["Charlie", 19, 78, "Chemistry"],
    ["Diana", 22, 95, "Biology"],
    ["Eve", 20, 88, "Mathematics"]
]

# Write CSV
csv_file = Path("data/students.csv")
with open(csv_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(students_data)

print(f"✅ CSV file '{csv_file}' berhasil dibuat")

# Read CSV
print("\n📖 Membaca CSV file:")
with open(csv_file, "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    headers = next(reader)  # Read headers
    print(f"Headers: {headers}")
    
    for row_num, row in enumerate(reader, 1):
        print(f"Row {row_num}: {dict(zip(headers, row))}")

# CSV with DictReader/DictWriter
print("\n📖 Menggunakan DictReader:")
with open(csv_file, "r", encoding="utf-8") as file:
    dict_reader = csv.DictReader(file)
    
    # Calculate statistics
    total_age = 0
    total_grade = 0
    count = 0
    
    for row in dict_reader:
        total_age += int(row["Age"])
        total_grade += int(row["Grade"])
        count += 1
        print(f"{row['Name']}: {row['Age']} years, Grade: {row['Grade']}")
    
    print(f"\nStatistics:")
    print(f"Average age: {total_age/count:.1f}")
    print(f"Average grade: {total_grade/count:.1f}")

# 6. JSON FILE HANDLING
print("\n6. JSON FILE HANDLING")
print("-" * 20)

# Create sample JSON data
company_data = {
    "company": "Tech Solutions",
    "employees": [
        {
            "id": 1,
            "name": "Alice Johnson",
            "position": "Software Engineer",
            "salary": 80000,
            "skills": ["Python", "JavaScript", "SQL"],
            "projects": {
                "current": "Web Application",
                "completed": ["API Development", "Database Design"]
            }
        },
        {
            "id": 2,
            "name": "Bob Smith",
            "position": "Data Scientist",
            "salary": 85000,
            "skills": ["Python", "R", "Machine Learning"],
            "projects": {
                "current": "Predictive Analytics",
                "completed": ["Data Pipeline", "Model Training"]
            }
        }
    ],
    "departments": {
        "Engineering": {"budget": 500000, "head": "Alice Johnson"},
        "Data Science": {"budget": 400000, "head": "Bob Smith"}
    }
}

# Write JSON
json_file = Path("data/company.json")
with open(json_file, "w", encoding="utf-8") as file:
    json.dump(company_data, file, indent=2, ensure_ascii=False)

print(f"✅ JSON file '{json_file}' berhasil dibuat")

# Read JSON
print("\n📖 Membaca JSON file:")
with open(json_file, "r", encoding="utf-8") as file:
    loaded_data = json.load(file)
    
    print(f"Company: {loaded_data['company']}")
    print(f"Number of employees: {len(loaded_data['employees'])}")
    
    for employee in loaded_data["employees"]:
        print(f"  {employee['name']} - {employee['position']}")
        print(f"    Skills: {', '.join(employee['skills'])}")
        print(f"    Current project: {employee['projects']['current']}")

# JSON string operations
print("\n🔧 JSON string operations:")
json_string = json.dumps({"name": "Alice", "age": 25}, ensure_ascii=False)
parsed_data = json.loads(json_string)

print(f"JSON string: {json_string}")
print(f"Parsed back: {parsed_data}")

# 7. BINARY FILE HANDLING
print("\n7. BINARY FILE HANDLING")
print("-" * 23)

# Write binary data
binary_data = b"This is binary data \x00\x01\x02\x03"
binary_file = Path("data/binary_file.bin")

with open(binary_file, "wb") as file:
    file.write(binary_data)

print(f"✅ Binary file '{binary_file}' berhasil dibuat")

# Read binary data
with open(binary_file, "rb") as file:
    read_binary = file.read()
    print(f"Binary data: {read_binary}")
    print(f"Length: {len(read_binary)} bytes")

# Working with images (example)
try:
    # Create a simple "image" data
    image_data = bytes(range(256))  # 256 bytes of data
    image_file = Path("data/sample_image.bin")
    
    with open(image_file, "wb") as file:
        file.write(image_data)
    
    print(f"✅ Sample 'image' file created: {image_file}")
    print(f"Size: {image_file.stat().st_size} bytes")
    
except Exception as e:
    print(f"❌ Error creating image file: {e}")

# 8. FILE UTILITIES
print("\n8. FILE UTILITIES")
print("-" * 17)

def get_file_info(file_path):
    """Get detailed file information"""
    path = Path(file_path)
    
    if not path.exists():
        return f"File '{file_path}' tidak ditemukan"
    
    stat = path.stat()
    
    info = {
        "name": path.name,
        "size": stat.st_size,
        "modified": stat.st_mtime,
        "is_file": path.is_file(),
        "is_dir": path.is_dir(),
        "extension": path.suffix
    }
    
    return info

def copy_file(source, destination):
    """Copy file from source to destination"""
    try:
        source_path = Path(source)
        dest_path = Path(destination)
        
        # Create destination directory if needed
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Copy file
        content = source_path.read_bytes()
        dest_path.write_bytes(content)
        
        return f"✅ File copied from {source} to {destination}"
    except Exception as e:
        return f"❌ Error copying file: {e}"

def delete_file(file_path):
    """Safely delete file"""
    try:
        path = Path(file_path)
        if path.exists():
            path.unlink()
            return f"✅ File '{file_path}' berhasil dihapus"
        else:
            return f"❌ File '{file_path}' tidak ditemukan"
    except Exception as e:
        return f"❌ Error deleting file: {e}"

# Test utilities
print("Testing file utilities:")
print(get_file_info("sample.txt"))
print(copy_file("sample.txt", "backup/sample_backup.txt"))
print(get_file_info("backup/sample_backup.txt"))

# 9. READING LARGE FILES
print("\n9. READING LARGE FILES")
print("-" * 22)

def create_large_file(filename, lines=1000):
    """Create a large file for testing"""
    with open(filename, "w", encoding="utf-8") as file:
        for i in range(lines):
            file.write(f"Line {i+1}: This is a sample line with some content.\n")
    return filename

def read_large_file_chunks(filename, chunk_size=1024):
    """Read large file in chunks"""
    chunk_count = 0
    total_chars = 0
    
    try:
        with open(filename, "r", encoding="utf-8") as file:
            while True:
                chunk = file.read(chunk_size)
                if not chunk:
                    break
                chunk_count += 1
                total_chars += len(chunk)
                
                # Process chunk (example: count characters)
                
        return f"Read {chunk_count} chunks, total {total_chars} characters"
    except Exception as e:
        return f"Error reading file: {e}"

def read_large_file_lines(filename, max_lines=10):
    """Read large file line by line (memory efficient)"""
    line_count = 0
    
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, 1):
                line_count += 1
                
                # Show first few lines
                if line_num <= max_lines:
                    print(f"  Line {line_num}: {line.strip()}")
                
                # In real scenario, you'd process each line here
                
        return f"Total processed: {line_count} lines"
    except Exception as e:
        return f"Error reading file: {e}"

# Test large file reading
large_file = create_large_file("large_file.txt", 100)
print(f"✅ Created large file: {large_file}")

print("\n📖 Reading large file in chunks:")
result = read_large_file_chunks(large_file)
print(result)

print("\n📖 Reading large file line by line:")
result = read_large_file_lines(large_file)
print(result)

# 10. PRACTICAL EXAMPLES
print("\n10. PRACTICAL EXAMPLES")
print("-" * 22)

# Log file analyzer
def analyze_log_file():
    """Create and analyze a sample log file"""
    log_entries = [
        "2024-01-01 10:00:00 INFO User login successful: alice@email.com",
        "2024-01-01 10:05:00 WARNING Failed login attempt: bob@email.com", 
        "2024-01-01 10:10:00 ERROR Database connection failed",
        "2024-01-01 10:15:00 INFO User logout: alice@email.com",
        "2024-01-01 10:20:00 INFO User login successful: charlie@email.com",
        "2024-01-01 10:25:00 ERROR File not found: /path/to/file.txt",
        "2024-01-01 10:30:00 WARNING High memory usage detected",
    ]
    
    # Create log file
    log_file = Path("logs/app.log")
    with open(log_file, "w", encoding="utf-8") as file:
        for entry in log_entries:
            file.write(entry + "\n")
    
    # Analyze log file
    stats = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    errors = []
    users = set()
    
    with open(log_file, "r", encoding="utf-8") as file:
        for line in file:
            # Count log levels
            for level in stats:
                if level in line:
                    stats[level] += 1
            
            # Collect errors
            if "ERROR" in line:
                errors.append(line.strip())
            
            # Extract user emails
            if "login" in line or "logout" in line:
                parts = line.split()
                for part in parts:
                    if "@" in part:
                        users.add(part)
    
    return {
        "total_lines": len(log_entries),
        "stats": stats,
        "errors": errors,
        "unique_users": list(users)
    }

# Configuration file manager
def create_config_file():
    """Create and manage configuration file"""
    config = {
        "database": {
            "host": "localhost",
            "port": 5432,
            "name": "myapp",
            "user": "admin"
        },
        "app": {
            "debug": True,
            "max_connections": 100,
            "timeout": 30
        },
        "features": {
            "enable_cache": True,
            "enable_logging": True,
            "enable_monitoring": False
        }
    }
    
    config_file = Path("config.json")
    with open(config_file, "w", encoding="utf-8") as file:
        json.dump(config, file, indent=2)
    
    return config_file

def read_config(config_file):
    """Read and validate configuration"""
    try:
        with open(config_file, "r", encoding="utf-8") as file:
            config = json.load(file)
        
        # Validate required sections
        required_sections = ["database", "app", "features"]
        for section in required_sections:
            if section not in config:
                return None, f"Missing required section: {section}"
        
        return config, None
    except Exception as e:
        return None, f"Error reading config: {e}"

# Test practical examples
print("🔍 Log file analysis:")
log_analysis = analyze_log_file()
print(f"  Total log entries: {log_analysis['total_lines']}")
print(f"  Log level stats: {log_analysis['stats']}")
print(f"  Errors found: {len(log_analysis['errors'])}")
print(f"  Unique users: {log_analysis['unique_users']}")

print("\n⚙️  Configuration management:")
config_file = create_config_file()
config, error = read_config(config_file)
if config:
    print(f"  ✅ Config loaded successfully")
    print(f"  Database: {config['database']['host']}:{config['database']['port']}")
    print(f"  Debug mode: {config['app']['debug']}")
else:
    print(f"  ❌ Config error: {error}")

# 11. CLEANUP
print("\n11. CLEANUP")
print("-" * 11)

# List files created during examples
created_files = [
    "sample.txt", "overwrite_test.txt", "large_file.txt", "config.json"
]

print("Files created during examples:")
for filename in created_files:
    path = Path(filename)
    if path.exists():
        size = path.stat().st_size
        print(f"  📄 {filename} ({size} bytes)")

# Clean up option (commented out for safety)
# print("\nTo clean up, you can delete these files manually or run:")
# print("import os")
# print("for file in created_files:")
# print("    if os.path.exists(file):")
# print("        os.remove(file)")

print("\n" + "="*50)
print("✅ Contoh file handling selesai!")
print("📁 File dan direktori telah dibuat untuk latihan.")
print("Lanjutkan ke exercises.py untuk latihan.")
print("="*50)