"""
Modul 8: Solusi File Handling
=============================

Solusi lengkap untuk latihan file handling dalam Python.
"""

print("=== SOLUSI MODUL 8: FILE HANDLING ===\n")

import os
import json
import csv
import random
import datetime
from pathlib import Path
from collections import defaultdict

# SOLUSI 1: Basic File Operations
print("SOLUSI 1: Basic File Operations")
print("-" * 27)

def create_text_file(filename, content):
    """Buat file dengan nama filename dan isi content"""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(content)
        return True
    except Exception:
        return False

def read_text_file(filename):
    """Baca seluruh isi file"""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return None
    except Exception:
        return None

def append_to_file(filename, new_content):
    """Tambahkan new_content ke akhir file"""
    try:
        with open(filename, "a", encoding="utf-8") as file:
            file.write(new_content)
        return True
    except Exception:
        return False

def count_lines_in_file(filename):
    """Hitung jumlah baris dalam file"""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return sum(1 for _ in file)
    except FileNotFoundError:
        return -1
    except Exception:
        return -1

# Test basic operations
test_filename = "test_file.txt"
test_content = "Hello Python!\nFile handling is fun!"

result = create_text_file(test_filename, test_content)
print(f"Create file result: {result}")

content = read_text_file(test_filename)
print(f"File content: {content}")

append_result = append_to_file(test_filename, "\nThis line was appended.")
print(f"Append result: {append_result}")

line_count = count_lines_in_file(test_filename)
print(f"Line count: {line_count}")

# SOLUSI 2: Error Handling
print("\nSOLUSI 2: Error Handling")
print("-" * 21)

def safe_file_operation(filename, operation="read", content=None):
    """Safe file operations dengan error handling"""
    try:
        if operation == "read":
            with open(filename, "r", encoding="utf-8") as file:
                result = file.read()
            return True, result
        elif operation == "write":
            if content is None:
                return False, "Content required for write operation"
            with open(filename, "w", encoding="utf-8") as file:
                file.write(content)
            return True, "File written successfully"
        elif operation == "append":
            if content is None:
                return False, "Content required for append operation"
            with open(filename, "a", encoding="utf-8") as file:
                file.write(content)
            return True, "Content appended successfully"
        else:
            return False, "Invalid operation. Use 'read', 'write', or 'append'"
    except FileNotFoundError:
        return False, "File tidak ditemukan"
    except PermissionError:
        return False, "Tidak ada izin akses file"
    except UnicodeDecodeError:
        return False, "Error encoding file"
    except Exception as e:
        return False, f"Error: {str(e)}"

def check_file_permissions(filename):
    """Cek permissions file"""
    path = Path(filename)
    
    exists = path.exists()
    readable = False
    writable = False
    
    if exists:
        readable = os.access(filename, os.R_OK)
        writable = os.access(filename, os.W_OK)
    
    return {
        "exists": exists,
        "readable": readable,
        "writable": writable
    }

# Test error handling
test_files = [test_filename, "nonexistent.txt"]
for filename in test_files:
    success, result = safe_file_operation(filename, "read")
    print(f"{filename}: {'✅' if success else '❌'} {result[:50] if success else result}")
    
    permissions = check_file_permissions(filename)
    print(f"  Permissions: {permissions}")

# SOLUSI 3: CSV File Processing
print("\nSOLUSI 3: CSV File Processing")
print("-" * 25)

def create_student_csv(filename):
    """Buat file CSV dengan data mahasiswa"""
    students = [
        ["Name", "Age", "Grade", "Subject", "City"],
        ["Alice Johnson", 20, 85, "Computer Science", "Jakarta"],
        ["Bob Smith", 21, 92, "Physics", "Bandung"],
        ["Charlie Brown", 19, 78, "Mathematics", "Surabaya"],
        ["Diana Prince", 22, 95, "Computer Science", "Jakarta"],
        ["Eve Adams", 20, 88, "Chemistry", "Yogyakarta"],
        ["Frank Miller", 23, 76, "Physics", "Bandung"],
        ["Grace Lee", 21, 91, "Mathematics", "Jakarta"],
        ["Henry Wilson", 19, 83, "Chemistry", "Surabaya"]
    ]
    
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerows(students)
        return True
    except Exception:
        return False

def read_and_analyze_csv(filename):
    """Baca CSV dan lakukan analisis"""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            
            students = list(reader)
            total_students = len(students)
            
            if total_students == 0:
                return {"error": "No students found"}
            
            # Analisis data
            ages = [int(student["Age"]) for student in students]
            grades = [int(student["Grade"]) for student in students]
            subjects = list(set(student["Subject"] for student in students))
            cities = list(set(student["City"] for student in students))
            
            # Top student
            top_student = max(students, key=lambda x: int(x["Grade"]))
            
            return {
                "total_students": total_students,
                "average_age": sum(ages) / len(ages),
                "average_grade": sum(grades) / len(grades),
                "subjects": subjects,
                "cities": cities,
                "top_student": f"{top_student['Name']} ({top_student['Grade']})"
            }
    except Exception as e:
        return {"error": str(e)}

def filter_students_csv(filename, min_grade=80):
    """Filter mahasiswa dengan grade >= min_grade"""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            
            filtered_students = []
            for student in reader:
                if int(student["Grade"]) >= min_grade:
                    filtered_students.append(student)
            
            return filtered_students
    except Exception:
        return []

def group_by_subject_csv(filename):
    """Group mahasiswa berdasarkan subject"""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            
            grouped = defaultdict(list)
            for student in reader:
                grouped[student["Subject"]].append(student)
            
            return dict(grouped)
    except Exception:
        return {}

# Test CSV operations
csv_filename = "students.csv"
create_student_csv(csv_filename)
print("✅ CSV file created")

analysis = read_and_analyze_csv(csv_filename)
print(f"Analysis: Total students: {analysis.get('total_students', 0)}")
print(f"  Average age: {analysis.get('average_age', 0):.1f}")
print(f"  Average grade: {analysis.get('average_grade', 0):.1f}")
print(f"  Subjects: {analysis.get('subjects', [])}")
print(f"  Top student: {analysis.get('top_student', 'N/A')}")

high_achievers = filter_students_csv(csv_filename, 85)
print(f"High achievers (>=85): {len(high_achievers)} students")

by_subject = group_by_subject_csv(csv_filename)
print(f"Students by subject: {list(by_subject.keys())}")

# SOLUSI 4: JSON File Processing
print("\nSOLUSI 4: JSON File Processing")
print("-" * 26)

def create_company_json(filename):
    """Buat file JSON dengan struktur company"""
    company_data = {
        "company_name": "Tech Solutions Indonesia",
        "founded_year": 2020,
        "locations": ["Jakarta", "Bandung", "Surabaya"],
        "employees": [
            {
                "id": 1,
                "name": "Alice Johnson",
                "position": "Senior Developer",
                "salary": 85000000,
                "skills": ["Python", "JavaScript", "React", "SQL"]
            },
            {
                "id": 2,
                "name": "Bob Smith",
                "position": "Data Scientist",
                "salary": 90000000,
                "skills": ["Python", "R", "Machine Learning", "Statistics"]
            },
            {
                "id": 3,
                "name": "Charlie Brown",
                "position": "DevOps Engineer",
                "salary": 80000000,
                "skills": ["Docker", "Kubernetes", "AWS", "Linux"]
            },
            {
                "id": 4,
                "name": "Diana Prince",
                "position": "UI/UX Designer",
                "salary": 70000000,
                "skills": ["Figma", "Adobe XD", "Sketch", "Prototyping"]
            }
        ],
        "departments": {
            "Engineering": {
                "budget": 500000000,
                "head": "Alice Johnson",
                "employees": [1, 2, 3]
            },
            "Design": {
                "budget": 200000000,
                "head": "Diana Prince",
                "employees": [4]
            }
        }
    }
    
    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(company_data, file, indent=2, ensure_ascii=False)
        return True
    except Exception:
        return False

def read_and_query_json(filename):
    """Baca JSON dan lakukan queries"""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
        
        employees = data.get("employees", [])
        departments = data.get("departments", {})
        
        # Analisis
        total_employees = len(employees)
        total_budget = sum(dept["budget"] for dept in departments.values())
        
        if total_employees > 0:
            average_salary = sum(emp["salary"] for emp in employees) / total_employees
        else:
            average_salary = 0
        
        departments_count = len(departments)
        
        # Semua skills unik
        all_skills = set()
        for employee in employees:
            all_skills.update(employee.get("skills", []))
        
        return {
            "total_employees": total_employees,
            "total_budget": total_budget,
            "average_salary": average_salary,
            "departments_count": departments_count,
            "skills_list": list(all_skills)
        }
    except Exception as e:
        return {"error": str(e)}

def update_employee_json(filename, employee_id, new_data):
    """Update data karyawan tertentu"""
    try:
        # Read current data
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
        
        # Find and update employee
        employees = data.get("employees", [])
        employee_found = False
        
        for employee in employees:
            if employee["id"] == employee_id:
                employee.update(new_data)
                employee_found = True
                break
        
        if not employee_found:
            return False
        
        # Write updated data
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
        
        return True
    except Exception:
        return False

def add_employee_json(filename, employee_data):
    """Tambah karyawan baru ke JSON"""
    try:
        # Read current data
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
        
        employees = data.get("employees", [])
        
        # Generate new ID
        max_id = max((emp["id"] for emp in employees), default=0)
        new_id = max_id + 1
        
        # Create new employee
        new_employee = {
            "id": new_id,
            **employee_data
        }
        
        # Add to employees list
        employees.append(new_employee)
        
        # Write updated data
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
        
        return new_id
    except Exception:
        return None

# Test JSON operations
json_filename = "company.json"
create_company_json(json_filename)
print("✅ JSON file created")

query_result = read_and_query_json(json_filename)
print(f"Company stats:")
print(f"  Total employees: {query_result.get('total_employees', 0)}")
print(f"  Average salary: Rp{query_result.get('average_salary', 0):,.0f}")
print(f"  Departments: {query_result.get('departments_count', 0)}")
print(f"  Unique skills: {len(query_result.get('skills_list', []))}")

update_result = update_employee_json(json_filename, 1, {"salary": 95000000})
print(f"Update result: {update_result}")

new_employee_id = add_employee_json(json_filename, {
    "name": "Eve Adams",
    "position": "Backend Developer",
    "salary": 75000000,
    "skills": ["Python", "Django", "PostgreSQL"]
})
print(f"New employee ID: {new_employee_id}")

# SOLUSI 5: File Utilities
print("\nSOLUSI 5: File Utilities")
print("-" * 20)

def get_directory_stats(directory_path):
    """Analisis direktori"""
    try:
        path = Path(directory_path)
        if not path.exists():
            return {"error": "Directory not found"}
        
        total_files = 0
        total_directories = 0
        total_size = 0
        file_types = defaultdict(int)
        largest_file = {"name": "", "size": 0}
        
        for item in path.rglob("*"):
            if item.is_file():
                total_files += 1
                size = item.stat().st_size
                total_size += size
                
                # File extension
                extension = item.suffix.lower() or "no_extension"
                file_types[extension] += 1
                
                # Largest file
                if size > largest_file["size"]:
                    largest_file = {"name": item.name, "size": size}
            
            elif item.is_dir():
                total_directories += 1
        
        return {
            "total_files": total_files,
            "total_directories": total_directories,
            "total_size": total_size,
            "file_types": dict(file_types),
            "largest_file": largest_file["name"] if largest_file["name"] else "N/A"
        }
    except Exception as e:
        return {"error": str(e)}

def backup_file(source_file, backup_dir="backup"):
    """Backup file ke direktori backup"""
    try:
        source_path = Path(source_file)
        if not source_path.exists():
            return None
        
        # Create backup directory
        backup_path = Path(backup_dir)
        backup_path.mkdir(exist_ok=True)
        
        # Generate backup filename with timestamp
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_filename = f"{source_path.stem}_{timestamp}{source_path.suffix}"
        backup_file_path = backup_path / backup_filename
        
        # Copy file
        content = source_path.read_bytes()
        backup_file_path.write_bytes(content)
        
        return str(backup_file_path)
    except Exception:
        return None

def cleanup_old_files(directory, days_old=7):
    """Hapus file yang lebih lama dari days_old hari"""
    try:
        path = Path(directory)
        if not path.exists():
            return []
        
        cutoff_time = datetime.datetime.now() - datetime.timedelta(days=days_old)
        deleted_files = []
        
        for file_path in path.iterdir():
            if file_path.is_file():
                # Check file modification time
                file_time = datetime.datetime.fromtimestamp(file_path.stat().st_mtime)
                if file_time < cutoff_time:
                    try:
                        file_path.unlink()
                        deleted_files.append(str(file_path))
                    except Exception:
                        continue
        
        return deleted_files
    except Exception:
        return []

def find_files_by_extension(directory, extension):
    """Cari semua file dengan extension tertentu"""
    try:
        path = Path(directory)
        if not path.exists():
            return []
        
        # Normalize extension
        if not extension.startswith("."):
            extension = "." + extension
        
        found_files = []
        for file_path in path.rglob(f"*{extension}"):
            if file_path.is_file():
                found_files.append(str(file_path))
        
        return found_files
    except Exception:
        return []

def copy_directory_structure(source_dir, dest_dir):
    """Copy struktur direktori tanpa file"""
    try:
        source_path = Path(source_dir)
        dest_path = Path(dest_dir)
        
        if not source_path.exists():
            return False
        
        # Create destination directory
        dest_path.mkdir(exist_ok=True)
        
        # Copy directory structure
        for item in source_path.rglob("*"):
            if item.is_dir():
                # Calculate relative path
                relative_path = item.relative_to(source_path)
                new_dir = dest_path / relative_path
                new_dir.mkdir(exist_ok=True)
        
        return True
    except Exception:
        return False

# Test file utilities
stats = get_directory_stats(".")
print(f"Directory stats:")
print(f"  Files: {stats.get('total_files', 0)}")
print(f"  Directories: {stats.get('total_directories', 0)}")
print(f"  Total size: {stats.get('total_size', 0)} bytes")

backup_path = backup_file(test_filename)
print(f"Backup created: {backup_path}")

txt_files = find_files_by_extension(".", ".txt")
print(f"TXT files found: {len(txt_files)}")

copy_result = copy_directory_structure(".", "structure_copy")
print(f"Structure copy result: {copy_result}")

# SOLUSI 6: Large File Processing
print("\nSOLUSI 6: Large File Processing")
print("-" * 27)

def create_large_csv(filename, num_records=10000):
    """Buat file CSV besar dengan data dummy"""
    try:
        departments = ["Engineering", "Marketing", "Sales", "HR", "Finance"]
        first_names = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Henry"]
        last_names = ["Johnson", "Smith", "Brown", "Wilson", "Davis", "Miller", "Lee", "Taylor"]
        
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Name", "Email", "Age", "Salary", "Department"])
            
            for i in range(1, num_records + 1):
                first_name = random.choice(first_names)
                last_name = random.choice(last_names)
                name = f"{first_name} {last_name}"
                email = f"{first_name.lower()}.{last_name.lower()}{i}@company.com"
                age = random.randint(22, 65)
                salary = random.randint(50000000, 150000000)
                department = random.choice(departments)
                
                writer.writerow([i, name, email, age, salary, department])
        
        return True
    except Exception:
        return False

def process_large_csv_chunks(filename, chunk_size=1000):
    """Proses file CSV besar dalam chunks"""
    try:
        total_records = 0
        total_salary = 0
        dept_distribution = defaultdict(int)
        
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            
            chunk = []
            for row in reader:
                chunk.append(row)
                
                if len(chunk) >= chunk_size:
                    # Process chunk
                    for record in chunk:
                        total_records += 1
                        total_salary += int(record["Salary"])
                        dept_distribution[record["Department"]] += 1
                    
                    chunk = []  # Reset chunk
            
            # Process remaining records
            for record in chunk:
                total_records += 1
                total_salary += int(record["Salary"])
                dept_distribution[record["Department"]] += 1
        
        avg_salary = total_salary / total_records if total_records > 0 else 0
        
        return {
            "total_records": total_records,
            "avg_salary": avg_salary,
            "dept_distribution": dict(dept_distribution)
        }
    except Exception as e:
        return {"error": str(e)}

def search_in_large_file(filename, search_term):
    """Cari term dalam file besar"""
    try:
        matches = []
        with open(filename, "r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, 1):
                if search_term.lower() in line.lower():
                    matches.append((line_num, line.strip()))
                    
                    # Limit results
                    if len(matches) >= 10:
                        break
        
        return matches
    except Exception:
        return []

def extract_sample_from_large_file(filename, sample_size=100):
    """Ekstrak sample random dari file besar"""
    try:
        # First pass: count total lines
        with open(filename, "r", encoding="utf-8") as file:
            total_lines = sum(1 for _ in file)
        
        if total_lines <= 1:  # Only header or empty
            return []
        
        # Select random line numbers (skip header)
        sample_lines = random.sample(range(2, total_lines + 1), min(sample_size, total_lines - 1))
        sample_lines.sort()
        
        # Second pass: extract selected lines
        selected_records = []
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for line_num, row in enumerate(reader, 2):  # Start from line 2 (after header)
                if line_num in sample_lines:
                    selected_records.append(row)
        
        return selected_records
    except Exception:
        return []

# Test large file processing
large_csv = "large_data.csv"
create_large_csv(large_csv, 1000)
print("✅ Large CSV created (1000 records)")

stats = process_large_csv_chunks(large_csv, 200)
print(f"Large file stats:")
print(f"  Total records: {stats.get('total_records', 0)}")
print(f"  Average salary: Rp{stats.get('avg_salary', 0):,.0f}")
print(f"  Departments: {list(stats.get('dept_distribution', {}).keys())}")

search_results = search_in_large_file(large_csv, "Alice")
print(f"Search results for 'Alice': {len(search_results)} matches found")

sample = extract_sample_from_large_file(large_csv, 5)
print(f"Sample extracted: {len(sample)} records")

# SOLUSI 7: Configuration Management
print("\nSOLUSI 7: Configuration Management")
print("-" * 30)

class ConfigManager:
    """Sistem manajemen konfigurasi"""
    
    def __init__(self, config_file="app_config.json"):
        self.config_file = config_file
        self.config = {}
        self.load_config()
    
    def load_config(self):
        """Load konfigurasi dari file"""
        try:
            if Path(self.config_file).exists():
                with open(self.config_file, "r", encoding="utf-8") as file:
                    self.config = json.load(file)
            else:
                # Default configuration
                self.config = self._get_default_config()
                self.save_config()
        except Exception:
            self.config = self._get_default_config()
    
    def _get_default_config(self):
        """Get default configuration"""
        return {
            "database": {
                "host": "localhost",
                "port": 5432,
                "name": "myapp",
                "user": "admin",
                "password": ""
            },
            "app": {
                "debug": False,
                "max_connections": 100,
                "timeout": 30,
                "log_level": "INFO"
            },
            "logging": {
                "enable": True,
                "log_file": "app.log",
                "max_size": 10485760,  # 10MB
                "backup_count": 5
            }
        }
    
    def save_config(self):
        """Simpan konfigurasi ke file"""
        try:
            with open(self.config_file, "w", encoding="utf-8") as file:
                json.dump(self.config, file, indent=2)
            return True
        except Exception:
            return False
    
    def get(self, key, default=None):
        """Get value dengan dot notation"""
        try:
            keys = key.split(".")
            value = self.config
            
            for k in keys:
                value = value[k]
            
            return value
        except (KeyError, TypeError):
            return default
    
    def set(self, key, value):
        """Set value dengan dot notation"""
        try:
            keys = key.split(".")
            config = self.config
            
            # Navigate to parent
            for k in keys[:-1]:
                if k not in config:
                    config[k] = {}
                config = config[k]
            
            # Set final value
            config[keys[-1]] = value
            return True
        except Exception:
            return False
    
    def validate_config(self):
        """Validasi konfigurasi"""
        required_sections = ["database", "app", "logging"]
        required_keys = {
            "database": ["host", "port", "name", "user"],
            "app": ["debug", "max_connections", "timeout"],
            "logging": ["enable", "log_file"]
        }
        
        try:
            # Check sections
            for section in required_sections:
                if section not in self.config:
                    return False
                
                # Check required keys in section
                for key in required_keys[section]:
                    if key not in self.config[section]:
                        return False
            
            return True
        except Exception:
            return False
    
    def reset_to_default(self):
        """Reset konfigurasi ke default"""
        self.config = self._get_default_config()
        return self.save_config()

# Test configuration management
config_mgr = ConfigManager("test_config.json")
print("✅ Configuration manager initialized")

# Test get/set
db_host = config_mgr.get("database.host")
print(f"Database host: {db_host}")

config_mgr.set("database.port", 3306)
config_mgr.save_config()

is_valid = config_mgr.validate_config()
print(f"Config valid: {is_valid}")

print("✅ Configuration management working")

# SOLUSI 8: Log File Analyzer
print("\nSOLUSI 8: Log File Analyzer")
print("-" * 23)

class LogAnalyzer:
    """Analisis file log"""
    
    def __init__(self, log_file):
        self.log_file = log_file
    
    def parse_log_line(self, line):
        """Parse single log line"""
        try:
            # Expected format: "YYYY-MM-DD HH:MM:SS LEVEL Message"
            parts = line.strip().split(" ", 3)
            if len(parts) >= 4:
                date = parts[0]
                time = parts[1]
                level = parts[2]
                message = parts[3]
                
                return {
                    "timestamp": f"{date} {time}",
                    "level": level,
                    "message": message
                }
            else:
                return None
        except Exception:
            return None
    
    def get_log_stats(self):
        """Analisis statistik log"""
        try:
            level_counts = defaultdict(int)
            errors = []
            timestamps = []
            total_lines = 0
            
            with open(self.log_file, "r", encoding="utf-8") as file:
                for line in file:
                    total_lines += 1
                    parsed = self.parse_log_line(line)
                    
                    if parsed:
                        level_counts[parsed["level"]] += 1
                        timestamps.append(parsed["timestamp"])
                        
                        if parsed["level"] == "ERROR":
                            errors.append(parsed["message"])
            
            # Date range
            date_range = {}
            if timestamps:
                date_range = {
                    "start": min(timestamps),
                    "end": max(timestamps)
                }
            
            return {
                "total_lines": total_lines,
                "level_counts": dict(level_counts),
                "date_range": date_range,
                "errors": errors
            }
        except Exception as e:
            return {"error": str(e)}
    
    def filter_by_level(self, level):
        """Filter log entries berdasarkan level"""
        try:
            filtered_entries = []
            
            with open(self.log_file, "r", encoding="utf-8") as file:
                for line in file:
                    parsed = self.parse_log_line(line)
                    if parsed and parsed["level"] == level:
                        filtered_entries.append(parsed)
            
            return filtered_entries
        except Exception:
            return []
    
    def filter_by_date_range(self, start_date, end_date):
        """Filter log entries berdasarkan range tanggal"""
        try:
            filtered_entries = []
            
            with open(self.log_file, "r", encoding="utf-8") as file:
                for line in file:
                    parsed = self.parse_log_line(line)
                    if parsed:
                        # Extract date from timestamp
                        log_date = parsed["timestamp"].split(" ")[0]
                        if start_date <= log_date <= end_date:
                            filtered_entries.append(parsed)
            
            return filtered_entries
        except Exception:
            return []
    
    def search_patterns(self, patterns):
        """Cari patterns tertentu dalam log"""
        try:
            pattern_matches = {pattern: [] for pattern in patterns}
            
            with open(self.log_file, "r", encoding="utf-8") as file:
                for line_num, line in enumerate(file, 1):
                    for pattern in patterns:
                        if pattern.lower() in line.lower():
                            pattern_matches[pattern].append((line_num, line.strip()))
            
            return pattern_matches
        except Exception:
            return {}
    
    def generate_report(self, output_file):
        """Generate laporan analisis ke file"""
        try:
            stats = self.get_log_stats()
            
            with open(output_file, "w", encoding="utf-8") as file:
                file.write("LOG ANALYSIS REPORT\n")
                file.write("=" * 50 + "\n\n")
                
                # Basic stats
                file.write(f"Total log entries: {stats.get('total_lines', 0)}\n")
                file.write(f"Date range: {stats.get('date_range', {})}\n\n")
                
                # Level distribution
                file.write("Log Level Distribution:\n")
                for level, count in stats.get('level_counts', {}).items():
                    file.write(f"  {level}: {count}\n")
                
                # Errors
                errors = stats.get('errors', [])
                if errors:
                    file.write(f"\nErrors Found ({len(errors)}):\n")
                    for i, error in enumerate(errors[:10], 1):  # Limit to 10
                        file.write(f"  {i}. {error}\n")
            
            return True
        except Exception:
            return False

def create_sample_log(filename):
    """Buat sample log file untuk testing"""
    log_entries = [
        "2024-01-01 10:00:00 INFO Application started",
        "2024-01-01 10:05:00 INFO User login successful: alice@email.com",
        "2024-01-01 10:10:00 WARNING Low memory detected",
        "2024-01-01 10:15:00 ERROR Database connection failed",
        "2024-01-01 10:20:00 INFO User logout: alice@email.com",
        "2024-01-01 10:25:00 ERROR File not found: /path/to/file.txt",
        "2024-01-01 10:30:00 WARNING High CPU usage detected",
        "2024-01-01 10:35:00 INFO User login successful: bob@email.com",
        "2024-01-01 10:40:00 ERROR Network timeout",
        "2024-01-01 10:45:00 INFO Application shutdown"
    ]
    
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for entry in log_entries:
                file.write(entry + "\n")
        return True
    except Exception:
        return False

# Test log analyzer
log_filename = "app.log"
create_sample_log(log_filename)
print("✅ Sample log created")

analyzer = LogAnalyzer(log_filename)
stats = analyzer.get_log_stats()
print(f"Log stats:")
print(f"  Total lines: {stats.get('total_lines', 0)}")
print(f"  Level counts: {stats.get('level_counts', {})}")
print(f"  Errors: {len(stats.get('errors', []))}")

errors = analyzer.filter_by_level("ERROR")
print(f"Errors found: {len(errors)}")

patterns = analyzer.search_patterns(["login", "error", "timeout"])
print(f"Patterns found: {[(p, len(matches)) for p, matches in patterns.items()]}")

analyzer.generate_report("log_report.txt")
print("✅ Log analysis completed")

print("\n" + "="*50)
print("🎉 SEMUA SOLUSI FILE HANDLING SELESAI!")
print("\n📚 KONSEP YANG DIPELAJARI:")
print("✅ Basic file operations: read, write, append")
print("✅ Error handling untuk file operations")
print("✅ CSV file processing dan analisis data")
print("✅ JSON file manipulation dan queries")
print("✅ File utilities dan directory management")
print("✅ Large file processing dengan chunks")
print("✅ Configuration management system")
print("✅ Log file analysis dan pattern searching")
print("✅ File backup dan cleanup utilities")
print("✅ Path handling dengan pathlib")
print("✅ Binary file operations")
print("✅ Performance considerations untuk file besar")
print("="*50)