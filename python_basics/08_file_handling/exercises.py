"""
Modul 8: Latihan File Handling
==============================

Latihan untuk menguasai file handling dalam Python.
"""

print("=== LATIHAN MODUL 8: FILE HANDLING ===\n")

import os
import json
import csv
from pathlib import Path

# LATIHAN 1: Basic File Operations
print("LATIHAN 1: Basic File Operations")
print("-" * 28)
print("Buat functions untuk operasi file dasar:")

def create_text_file(filename, content):
    # TODO: Buat file dengan nama filename dan isi content
    # Gunakan encoding='utf-8'
    # Return True jika berhasil, False jika gagal
    pass

def read_text_file(filename):
    # TODO: Baca seluruh isi file
    # Return content jika berhasil, None jika file tidak ada
    pass

def append_to_file(filename, new_content):
    # TODO: Tambahkan new_content ke akhir file
    # Return True jika berhasil, False jika gagal
    pass

def count_lines_in_file(filename):
    # TODO: Hitung jumlah baris dalam file
    # Return jumlah baris, -1 jika file tidak ada
    pass

# Test basic operations
try:
    result = create_text_file("test_file.txt", "Hello Python!\nFile handling is fun!")
    print(f"Create file result: {result}")
    
    content = read_text_file("test_file.txt")
    print(f"File content: {content}")
    
    append_result = append_to_file("test_file.txt", "\nThis line was appended.")
    print(f"Append result: {append_result}")
    
    line_count = count_lines_in_file("test_file.txt")
    print(f"Line count: {line_count}")
except:
    print("❌ Belum implementasi basic file operations")

# LATIHAN 2: Error Handling
print("\nLATIHAN 2: Error Handling")
print("-" * 22)
print("Implementasi error handling untuk file operations:")

def safe_file_operation(filename, operation="read", content=None):
    # TODO: Implementasi safe file operations dengan error handling
    # operation bisa "read", "write", "append"
    # Return tuple (success, result_or_error_message)
    
    # Contoh struktur:
    # try:
    #     if operation == "read":
    #         # baca file
    #     elif operation == "write":
    #         # tulis file
    #     elif operation == "append":
    #         # append ke file
    #     return True, result
    # except FileNotFoundError:
    #     return False, "File tidak ditemukan"
    # except PermissionError:
    #     return False, "Tidak ada izin akses file"
    # except Exception as e:
    #     return False, f"Error: {str(e)}"
    pass

def check_file_permissions(filename):
    # TODO: Cek apakah file bisa dibaca dan ditulis
    # Return dictionary: {"readable": bool, "writable": bool, "exists": bool}
    pass

# Test error handling
test_files = ["test_file.txt", "nonexistent.txt", "/root/restricted.txt"]
for filename in test_files:
    try:
        success, result = safe_file_operation(filename, "read")
        print(f"{filename}: {'✅' if success else '❌'} {result[:50] if success else result}")
        
        permissions = check_file_permissions(filename)
        print(f"  Permissions: {permissions}")
    except:
        print(f"{filename}: ❌ Belum implementasi")

# LATIHAN 3: CSV File Processing
print("\nLATIHAN 3: CSV File Processing")
print("-" * 26)
print("Bekerja dengan file CSV:")

def create_student_csv(filename):
    # TODO: Buat file CSV dengan data mahasiswa
    # Headers: Name, Age, Grade, Subject, City
    # Buat minimal 5 mahasiswa dengan data yang bervariasi
    students = [
        # TODO: Tambahkan data mahasiswa
        # ["Name", "Age", "Grade", "Subject", "City"],
        # ["Alice", 20, 85, "Computer Science", "Jakarta"],
        # ...
    ]
    
    # TODO: Tulis ke CSV file
    pass

def read_and_analyze_csv(filename):
    # TODO: Baca CSV dan lakukan analisis
    # Return dictionary dengan:
    # - total_students: jumlah mahasiswa
    # - average_age: rata-rata umur
    # - average_grade: rata-rata nilai
    # - subjects: list unique subjects
    # - cities: list unique cities
    # - top_student: mahasiswa dengan nilai tertinggi
    pass

def filter_students_csv(filename, min_grade=80):
    # TODO: Filter mahasiswa dengan grade >= min_grade
    # Return list of students yang memenuhi kriteria
    pass

def group_by_subject_csv(filename):
    # TODO: Group mahasiswa berdasarkan subject
    # Return dictionary: {subject: [list of students]}
    pass

# Test CSV operations
try:
    create_student_csv("students.csv")
    print("✅ CSV file created")
    
    analysis = read_and_analyze_csv("students.csv")
    print(f"Analysis: {analysis}")
    
    high_achievers = filter_students_csv("students.csv", 85)
    print(f"High achievers: {high_achievers}")
    
    by_subject = group_by_subject_csv("students.csv")
    print(f"Students by subject: {list(by_subject.keys())}")
except:
    print("❌ Belum implementasi CSV operations")

# LATIHAN 4: JSON File Processing  
print("\nLATIHAN 4: JSON File Processing")
print("-" * 27)
print("Bekerja dengan file JSON:")

def create_company_json(filename):
    # TODO: Buat file JSON dengan struktur company
    company_data = {
        # TODO: Buat struktur data company dengan:
        # - company_name
        # - employees (list of dict dengan id, name, position, salary, skills)
        # - departments (dict dengan department_name: {budget, head, employees})
        # - founded_year
        # - locations (list of cities)
    }
    
    # TODO: Simpan ke JSON file dengan indent=2
    pass

def read_and_query_json(filename):
    # TODO: Baca JSON dan lakukan queries
    # Return dictionary dengan:
    # - total_employees: jumlah karyawan
    # - total_budget: total budget semua department
    # - average_salary: rata-rata gaji
    # - departments_count: jumlah department
    # - skills_list: semua skills unique
    pass

def update_employee_json(filename, employee_id, new_data):
    # TODO: Update data karyawan tertentu
    # new_data adalah dictionary dengan field yang akan diupdate
    # Return True jika berhasil, False jika employee tidak ditemukan
    pass

def add_employee_json(filename, employee_data):
    # TODO: Tambah karyawan baru ke JSON
    # employee_data: {"name": str, "position": str, "salary": int, "skills": list}
    # Generate ID otomatis (max_id + 1)
    # Return employee_id jika berhasil, None jika gagal
    pass

# Test JSON operations
try:
    create_company_json("company.json")
    print("✅ JSON file created")
    
    query_result = read_and_query_json("company.json")
    print(f"Company stats: {query_result}")
    
    update_result = update_employee_json("company.json", 1, {"salary": 90000})
    print(f"Update result: {update_result}")
    
    new_employee_id = add_employee_json("company.json", {
        "name": "New Employee", 
        "position": "Developer", 
        "salary": 75000, 
        "skills": ["Python", "Django"]
    })
    print(f"New employee ID: {new_employee_id}")
except:
    print("❌ Belum implementasi JSON operations")

# LATIHAN 5: File Utilities
print("\nLATIHAN 5: File Utilities")
print("-" * 21)
print("Buat utility functions untuk file management:")

def get_directory_stats(directory_path):
    # TODO: Analisis direktori
    # Return dictionary dengan:
    # - total_files: jumlah file
    # - total_directories: jumlah subdirectory
    # - total_size: total ukuran semua file (bytes)
    # - file_types: dictionary {extension: count}
    # - largest_file: nama file terbesar
    pass

def backup_file(source_file, backup_dir="backup"):
    # TODO: Backup file ke direktori backup
    # Jika backup_dir tidak ada, buat direktori
    # Nama backup: original_filename_YYYYMMDD_HHMMSS.ext
    # Return path file backup jika berhasil, None jika gagal
    pass

def cleanup_old_files(directory, days_old=7):
    # TODO: Hapus file yang lebih lama dari days_old hari
    # Return list file yang dihapus
    pass

def find_files_by_extension(directory, extension):
    # TODO: Cari semua file dengan extension tertentu
    # extension bisa ".txt", ".py", ".json", dll
    # Return list path file yang ditemukan
    pass

def copy_directory_structure(source_dir, dest_dir):
    # TODO: Copy struktur direktori (tanpa file)
    # Buat semua subdirectory yang ada di source_dir ke dest_dir
    # Return True jika berhasil, False jika gagal
    pass

# Test file utilities
try:
    stats = get_directory_stats(".")
    print(f"Directory stats: {stats}")
    
    backup_path = backup_file("test_file.txt")
    print(f"Backup created: {backup_path}")
    
    txt_files = find_files_by_extension(".", ".txt")
    print(f"TXT files found: {len(txt_files)}")
    
    copy_result = copy_directory_structure(".", "structure_copy")
    print(f"Structure copy result: {copy_result}")
except:
    print("❌ Belum implementasi file utilities")

# LATIHAN 6: Large File Processing
print("\nLATIHAN 6: Large File Processing")
print("-" * 28)
print("Bekerja dengan file besar secara efisien:")

def create_large_csv(filename, num_records=10000):
    # TODO: Buat file CSV besar dengan num_records baris
    # Format: ID, Name, Email, Age, Salary, Department
    # Gunakan data dummy yang realistis
    pass

def process_large_csv_chunks(filename, chunk_size=1000):
    # TODO: Proses file CSV besar dalam chunks
    # Hitung statistik: total_records, avg_salary, dept_distribution
    # Return dictionary dengan hasil statistik
    pass

def search_in_large_file(filename, search_term):
    # TODO: Cari term dalam file besar tanpa load seluruh file
    # Return list tuples: (line_number, line_content) yang mengandung search_term
    # Limit hasil maksimal 10 matches
    pass

def extract_sample_from_large_file(filename, sample_size=100):
    # TODO: Ekstrak sample random dari file besar
    # Return list baris yang dipilih secara random
    pass

# Test large file processing
try:
    create_large_csv("large_data.csv", 1000)
    print("✅ Large CSV created")
    
    stats = process_large_csv_chunks("large_data.csv", 200)
    print(f"Large file stats: {stats}")
    
    search_results = search_in_large_file("large_data.csv", "Alice")
    print(f"Search results: {len(search_results)} matches found")
    
    sample = extract_sample_from_large_file("large_data.csv", 5)
    print(f"Sample extracted: {len(sample)} records")
except:
    print("❌ Belum implementasi large file processing")

# LATIHAN 7: Configuration Management
print("\nLATIHAN 7: Configuration Management")
print("-" * 31)
print("Sistem manajemen konfigurasi:")

class ConfigManager:
    def __init__(self, config_file="app_config.json"):
        # TODO: Initialize dengan config file
        self.config_file = config_file
        self.config = {}
        # Load config jika file ada
    
    def load_config(self):
        # TODO: Load konfigurasi dari file
        # Jika file tidak ada, gunakan default config
        # Default config harus punya: database, app, logging sections
        pass
    
    def save_config(self):
        # TODO: Simpan konfigurasi ke file
        pass
    
    def get(self, key, default=None):
        # TODO: Get value dari config dengan dot notation
        # Contoh: get("database.host") -> config["database"]["host"]
        pass
    
    def set(self, key, value):
        # TODO: Set value ke config dengan dot notation
        # Contoh: set("database.port", 5432)
        pass
    
    def validate_config(self):
        # TODO: Validasi konfigurasi
        # Cek apakah semua required sections dan keys ada
        # Return True jika valid, False jika tidak
        pass
    
    def reset_to_default(self):
        # TODO: Reset konfigurasi ke default values
        pass

# Test configuration management
try:
    config_mgr = ConfigManager("test_config.json")
    config_mgr.load_config()
    
    # Test get/set
    db_host = config_mgr.get("database.host")
    print(f"Database host: {db_host}")
    
    config_mgr.set("database.port", 3306)
    config_mgr.save_config()
    
    is_valid = config_mgr.validate_config()
    print(f"Config valid: {is_valid}")
    
    print("✅ Configuration management working")
except:
    print("❌ Belum implementasi ConfigManager")

# LATIHAN 8: Log File Analyzer
print("\nLATIHAN 8: Log File Analyzer")
print("-" * 24)
print("Analisis file log:")

class LogAnalyzer:
    def __init__(self, log_file):
        # TODO: Initialize dengan log file
        self.log_file = log_file
    
    def parse_log_line(self, line):
        # TODO: Parse single log line
        # Format: "YYYY-MM-DD HH:MM:SS LEVEL Message"
        # Return dict: {"timestamp": str, "level": str, "message": str}
        pass
    
    def get_log_stats(self):
        # TODO: Analisis statistik log
        # Return dict dengan:
        # - total_lines: jumlah baris
        # - level_counts: {"INFO": count, "WARNING": count, "ERROR": count}
        # - date_range: {"start": first_date, "end": last_date}
        # - errors: list of error messages
        pass
    
    def filter_by_level(self, level):
        # TODO: Filter log entries berdasarkan level
        # Return list of log entries dengan level tertentu
        pass
    
    def filter_by_date_range(self, start_date, end_date):
        # TODO: Filter log entries berdasarkan range tanggal
        # Format date: "YYYY-MM-DD"
        # Return list of log entries dalam range
        pass
    
    def search_patterns(self, patterns):
        # TODO: Cari patterns tertentu dalam log
        # patterns: list of strings to search for
        # Return dict: {pattern: [list of matching lines]}
        pass
    
    def generate_report(self, output_file):
        # TODO: Generate laporan analisis ke file
        # Include: stats, top errors, patterns found
        pass

def create_sample_log(filename):
    # TODO: Buat sample log file untuk testing
    # Include various log levels dan timestamps
    log_entries = [
        # TODO: Tambahkan sample log entries
        # "2024-01-01 10:00:00 INFO Application started",
        # "2024-01-01 10:05:00 WARNING Low memory detected",
        # ...
    ]
    
    # TODO: Tulis ke file
    pass

# Test log analyzer
try:
    create_sample_log("app.log")
    
    analyzer = LogAnalyzer("app.log")
    stats = analyzer.get_log_stats()
    print(f"Log stats: {stats}")
    
    errors = analyzer.filter_by_level("ERROR")
    print(f"Errors found: {len(errors)}")
    
    patterns = analyzer.search_patterns(["login", "error", "timeout"])
    print(f"Patterns found: {list(patterns.keys())}")
    
    analyzer.generate_report("log_report.txt")
    print("✅ Log analysis completed")
except:
    print("❌ Belum implementasi LogAnalyzer")

# LATIHAN 9: File Encryption/Decryption (Simple)
print("\nLATIHAN 9: Simple File Encryption")
print("-" * 30)
print("Enkripsi/dekripsi file sederhana:")

def simple_encrypt(text, shift=3):
    # TODO: Implementasi Caesar cipher
    # Shift setiap karakter dengan nilai shift
    # Return encrypted text
    pass

def simple_decrypt(encrypted_text, shift=3):
    # TODO: Dekripsi Caesar cipher
    # Return decrypted text
    pass

def encrypt_file(input_file, output_file, shift=3):
    # TODO: Enkripsi seluruh file
    # Read input_file, encrypt content, write to output_file
    # Return True jika berhasil, False jika gagal
    pass

def decrypt_file(input_file, output_file, shift=3):
    # TODO: Dekripsi seluruh file
    # Read input_file, decrypt content, write to output_file
    # Return True jika berhasil, False jika gagal
    pass

def check_encryption_integrity(original_file, decrypted_file):
    # TODO: Cek apakah file yang didekripsi sama dengan original
    # Return True jika identical, False jika tidak
    pass

# Test encryption
try:
    # Test simple encryption
    original_text = "Hello Python File Handling!"
    encrypted = simple_encrypt(original_text)
    decrypted = simple_decrypt(encrypted)
    
    print(f"Original: {original_text}")
    print(f"Encrypted: {encrypted}")
    print(f"Decrypted: {decrypted}")
    
    # Test file encryption
    encrypt_result = encrypt_file("test_file.txt", "encrypted_file.enc")
    decrypt_result = decrypt_file("encrypted_file.enc", "decrypted_file.txt")
    
    integrity_check = check_encryption_integrity("test_file.txt", "decrypted_file.txt")
    
    print(f"Encryption: {encrypt_result}")
    print(f"Decryption: {decrypt_result}")
    print(f"Integrity check: {integrity_check}")
except:
    print("❌ Belum implementasi encryption")

# LATIHAN 10: File Backup System
print("\nLATIHAN 10: File Backup System")
print("-" * 26)
print("Sistem backup file otomatis:")

class BackupSystem:
    def __init__(self, source_dir, backup_dir):
        # TODO: Initialize backup system
        self.source_dir = Path(source_dir)
        self.backup_dir = Path(backup_dir)
        # Buat backup directory jika belum ada
    
    def create_backup(self, backup_name=None):
        # TODO: Buat backup lengkap dari source directory
        # backup_name format: "backup_YYYYMMDD_HHMMSS" jika None
        # Return path backup directory yang dibuat
        pass
    
    def list_backups(self):
        # TODO: List semua backup yang ada
        # Return list tuples: (backup_name, creation_date, size)
        pass
    
    def restore_backup(self, backup_name, restore_dir):
        # TODO: Restore backup ke directory tertentu
        # Return True jika berhasil, False jika gagal
        pass
    
    def delete_old_backups(self, keep_count=5):
        # TODO: Hapus backup lama, sisakan keep_count backup terbaru
        # Return list backup yang dihapus
        pass
    
    def verify_backup(self, backup_name):
        # TODO: Verifikasi integritas backup
        # Bandingkan checksum file source dengan backup
        # Return dict: {"verified": bool, "details": list}
        pass
    
    def incremental_backup(self, last_backup_name):
        # TODO: Buat incremental backup (hanya file yang berubah)
        # Bandingkan dengan last_backup_name
        # Return path incremental backup
        pass

# Test backup system
try:
    backup_sys = BackupSystem(".", "backups")
    
    backup_path = backup_sys.create_backup("test_backup")
    print(f"Backup created: {backup_path}")
    
    backups = backup_sys.list_backups()
    print(f"Available backups: {len(backups)}")
    
    verification = backup_sys.verify_backup("test_backup")
    print(f"Backup verification: {verification}")
    
    print("✅ Backup system working")
except:
    print("❌ Belum implementasi BackupSystem")

print("\n" + "="*50)
print("📝 TUGAS LATIHAN:")
print("1. Lengkapi semua function yang bertanda TODO")
print("2. Test setiap function dengan berbagai skenario")
print("3. Implementasi proper error handling")
print("4. Perhatikan memory efficiency untuk large files")
print("5. Test edge cases: file kosong, permission denied, dll")
print("6. Cek solutions.py untuk pembahasan lengkap")
print("="*50)