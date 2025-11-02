"""
Modul 10: Latihan Modules dan Packages
======================================

Latihan untuk mempraktikkan penggunaan modules dan packages dalam Python.
"""

# LATIHAN 1: BASIC MODULE USAGE
print("=== LATIHAN 1: BASIC MODULE USAGE ===")
print("Praktikkan penggunaan modules built-in Python:")
print()

def latihan_1a():
    """
    Menggunakan math module:
    1. Import math module
    2. Hitung area lingkaran dengan radius 5 (π * r²)
    3. Hitung faktorial dari 6
    4. Hitung akar kuadrat dari 144
    5. Print semua hasil
    """
    # TODO: Implementasikan penggunaan math module
    pass

def latihan_1b():
    """
    Menggunakan datetime module:
    1. Import datetime module
    2. Dapatkan tanggal dan waktu sekarang
    3. Dapatkan tanggal hari ini saja
    4. Buat tanggal untuk 1 Januari 2024
    5. Hitung selisih hari dari sekarang ke tanggal tersebut
    """
    # TODO: Implementasikan penggunaan datetime module
    pass

def latihan_1c():
    """
    Menggunakan random module:
    1. Import random module
    2. Generate 5 angka random antara 1-100
    3. Pilih random element dari list ['apple', 'banana', 'orange']
    4. Shuffle list [1, 2, 3, 4, 5] dan print hasilnya
    """
    # TODO: Implementasikan penggunaan random module
    pass

# LATIHAN 2: MODULE EXPLORATION
print("=== LATIHAN 2: MODULE EXPLORATION ===")

def latihan_2a():
    """
    Eksplorasi sys module:
    1. Print versi Python
    2. Print platform sistem
    3. Print Python executable path
    4. Print command line arguments
    5. Print module search path (sys.path)
    """
    # TODO: Implementasikan eksplorasi sys module
    pass

def latihan_2b():
    """
    Eksplorasi os module:
    1. Print current working directory
    2. List semua files di current directory
    3. Print environment variable PATH
    4. Check apakah file 'test.txt' exists
    5. Get file size dari file yang ada
    """
    # TODO: Implementasikan eksplorasi os module
    pass

def latihan_2c():
    """
    Module introspection:
    1. Import json module
    2. Print nama module (__name__)
    3. Print docstring module (__doc__)
    4. List semua attributes dengan dir()
    5. Filter hanya functions yang public (tidak dimulai dengan _)
    """
    # TODO: Implementasikan module introspection
    pass

# LATIHAN 3: CREATING CUSTOM MODULES
print("=== LATIHAN 3: CREATING CUSTOM MODULES ===")

def latihan_3a():
    """
    Buat module 'math_operations.py' dengan:
    1. Function add(a, b) yang return a + b
    2. Function multiply(a, b) yang return a * b
    3. Function power(base, exp) yang return base^exp
    4. Constant PI = 3.14159
    5. Function circle_area(radius) yang return π * r²
    6. if __name__ == "__main__": block untuk testing
    """
    # TODO: Buat file math_operations.py dengan content di atas
    pass

def latihan_3b():
    """
    Buat module 'string_helpers.py' dengan:
    1. Function reverse_string(text) 
    2. Function count_words(text)
    3. Function is_palindrome(text)
    4. Function remove_vowels(text)
    5. Function capitalize_first_letter(text)
    6. Testing di if __name__ == "__main__": block
    """
    # TODO: Buat file string_helpers.py
    pass

def latihan_3c():
    """
    Test custom modules:
    1. Import math_operations dan test semua functions
    2. Import string_helpers dan test semua functions
    3. Import specific functions dengan from ... import
    4. Use alias untuk import modules
    """
    # TODO: Test kedua custom modules yang dibuat
    pass

# LATIHAN 4: PACKAGE CREATION
print("=== LATIHAN 4: PACKAGE CREATION ===")

def latihan_4():
    """
    Buat package 'utilities' dengan struktur:
    utilities/
    ├── __init__.py
    ├── math_tools.py
    ├── text_tools.py
    └── file_tools.py
    
    __init__.py harus:
    1. Import main classes/functions dari submodules
    2. Define __version__ = "1.0.0"
    3. Define __all__ list
    4. Function get_package_info()
    
    math_tools.py - class Calculator dengan basic operations
    text_tools.py - class TextAnalyzer dengan text analysis functions
    file_tools.py - class FileHandler dengan file operations
    """
    # TODO: Buat package structure seperti di atas
    pass

# LATIHAN 5: ADVANCED IMPORTS
print("=== LATIHAN 5: ADVANCED IMPORTS ===")

def latihan_5a():
    """
    Dynamic imports:
    1. Buat function import_module_safely(module_name) yang:
       - Try import module
       - Return module jika berhasil
       - Return None dan print error jika gagal
    2. Test dengan modules: ['math', 'os', 'nonexistent_module']
    """
    # TODO: Implementasikan dynamic imports
    pass

def latihan_5b():
    """
    Conditional imports dengan fallback:
    1. Try import 'numpy', jika gagal use 'array' module
    2. Try import 'requests', jika gagal use 'urllib' 
    3. Print hasil import dan module yang berhasil di-import
    """
    # TODO: Implementasikan conditional imports
    pass

def latihan_5c():
    """
    Module reloading:
    1. Import custom module
    2. Modify module file programmatically
    3. Reload module menggunakan importlib.reload()
    4. Test perubahan sudah ter-apply
    """
    # TODO: Implementasikan module reloading
    pass

# LATIHAN 6: PACKAGE USAGE
print("=== LATIHAN 6: PACKAGE USAGE ===")

def latihan_6a():
    """
    Test package 'utilities' yang dibuat di latihan 4:
    1. Import entire package
    2. Test Calculator class
    3. Test TextAnalyzer class  
    4. Test FileHandler class
    5. Print package info
    """
    # TODO: Test utilities package
    pass

def latihan_6b():
    """
    Specific imports dari package:
    1. Import hanya Calculator dari utilities.math_tools
    2. Import hanya specific functions dari utilities.text_tools
    3. Use alias untuk imports
    4. Test imported items
    """
    # TODO: Implementasikan specific imports
    pass

# LATIHAN 7: MODULE PATH MANIPULATION
print("=== LATIHAN 7: MODULE PATH MANIPULATION ===")

def latihan_7():
    """
    Module path manipulation:
    1. Print current sys.path
    2. Add custom directory ke sys.path
    3. Create module di custom directory
    4. Import module dari custom directory
    5. Remove custom directory dari sys.path
    """
    # TODO: Implementasikan path manipulation
    pass

# LATIHAN 8: ERROR HANDLING WITH IMPORTS
print("=== LATIHAN 8: ERROR HANDLING WITH IMPORTS ===")

def latihan_8():
    """
    Safe import dengan error handling:
    1. Buat function safe_import(module_name, package=None) yang:
       - Handle ImportError
       - Handle ModuleNotFoundError
       - Return tuple (module, success_status, error_message)
    2. Test dengan berbagai scenarios:
       - Valid module name
       - Invalid module name
       - Valid package.module
       - Invalid package.module
    """
    # TODO: Implementasikan safe import function
    pass

# LATIHAN 9: MODULE DOCUMENTATION
print("=== LATIHAN 9: MODULE DOCUMENTATION ===")

def latihan_9():
    """
    Create well-documented module 'data_processor.py':
    1. Module-level docstring dengan description, author, version
    2. Class DataProcessor dengan docstring
    3. Methods dengan proper docstrings (args, returns, raises)
    4. Use type hints
    5. Example usage di docstring
    6. Generate documentation menggunakan help()
    """
    # TODO: Buat documented module
    pass

# LATIHAN 10: CLI APPLICATION WITH PACKAGES
print("=== LATIHAN 10: CLI APPLICATION WITH PACKAGES ===")

def latihan_10():
    """
    Buat command-line application menggunakan package:
    
    Struktur:
    cli_app/
    ├── __init__.py
    ├── __main__.py  (entry point)
    ├── commands/
    │   ├── __init__.py
    │   ├── calc.py
    │   ├── text.py
    │   └── file.py
    └── utils/
        ├── __init__.py
        └── helpers.py
    
    CLI Usage:
    python -m cli_app calc 5 + 3
    python -m cli_app text "hello world" upper
    python -m cli_app file list
    
    Features:
    1. Argument parsing
    2. Command dispatch
    3. Error handling
    4. Help messages
    """
    # TODO: Buat CLI application dengan package structure
    pass

# LATIHAN 11: TESTING MODULES
print("=== LATIHAN 11: TESTING MODULES ===")

def latihan_11():
    """
    Create test suite untuk modules:
    1. Buat test_math_operations.py untuk test math_operations module
    2. Buat test_utilities.py untuk test utilities package
    3. Use unittest framework
    4. Test normal cases dan edge cases
    5. Test error conditions
    6. Run tests dan generate report
    """
    # TODO: Implementasikan testing untuk modules
    pass

# LATIHAN 12: PACKAGE DISTRIBUTION
print("=== LATIHAN 12: PACKAGE DISTRIBUTION ===")

def latihan_12():
    """
    Prepare package untuk distribution:
    1. Create setup.py untuk utilities package
    2. Create requirements.txt
    3. Create README.md untuk package
    4. Create proper directory structure
    5. Add version info dan metadata
    6. Test local installation dengan pip install -e .
    """
    # TODO: Setup package distribution
    pass

# BONUS LATIHAN: NAMESPACE PACKAGES
print("=== BONUS LATIHAN: NAMESPACE PACKAGES ===")

def bonus_latihan():
    """
    Experiment dengan namespace packages:
    1. Create namespace package (tanpa __init__.py)
    2. Add modules ke namespace dari berbagai locations
    3. Test import dari namespace package
    4. Understand perbedaan dengan regular packages
    """
    # TODO: Experiment dengan namespace packages
    pass

# PANDUAN PENGERJAAN
print("\n" + "="*50)
print("📋 PANDUAN PENGERJAAN LATIHAN")
print("="*50)
print("1. Kerjakan latihan secara berurutan")
print("2. Buat file-file module/package yang diminta")
print("3. Test setiap module yang dibuat")
print("4. Gunakan proper error handling")
print("5. Add documentation ke modules")
print("6. Organize files dengan struktur yang bersih")
print("7. Test imports dari berbagai ways")
print("8. Verify package functionality")
print()
print("💡 TIPS:")
print("- Mulai dengan modules sederhana")
print("- Build complexity gradually")
print("- Test imports setelah membuat modules")
print("- Use __init__.py untuk package setup")
print("- Follow Python naming conventions")
print("- Add proper docstrings")
print("- Test dengan different Python versions jika mungkin")
print()
print("📁 STRUCTURE YANG AKAN DIBUAT:")
print("current_directory/")
print("├── math_operations.py")
print("├── string_helpers.py")
print("├── data_processor.py")
print("├── utilities/")
print("│   ├── __init__.py")
print("│   ├── math_tools.py")
print("│   ├── text_tools.py")
print("│   └── file_tools.py")
print("├── cli_app/")
print("│   ├── __init__.py")
print("│   ├── __main__.py")
print("│   ├── commands/")
print("│   └── utils/")
print("└── tests/")
print("    ├── test_math_operations.py")
print("    └── test_utilities.py")
print()
print("🚀 Selamat mengerjakan!")
print("Lihat solutions.py untuk referensi jawaban.")
print("="*50)