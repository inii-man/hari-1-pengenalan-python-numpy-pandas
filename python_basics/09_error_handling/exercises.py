"""
Modul 9: Latihan Error Handling
===============================

Latihan untuk mempraktikkan error handling dalam Python.
"""

# LATIHAN 1: BASIC ERROR HANDLING
print("=== LATIHAN 1: BASIC ERROR HANDLING ===")
print("Buatlah fungsi yang menangani error dasar:")
print()

def latihan_1():
    """
    Buat fungsi safe_input() yang:
    1. Meminta input angka dari user
    2. Menangani error jika input bukan angka
    3. Return angka atau None jika error
    """
    # TODO: Implementasikan fungsi safe_input()
    pass

def latihan_1_pembagi():
    """
    Buat fungsi safe_divide(a, b) yang:
    1. Membagi a dengan b
    2. Menangani ZeroDivisionError
    3. Menangani TypeError jika input bukan angka
    4. Return hasil atau pesan error yang sesuai
    """
    # TODO: Implementasikan fungsi safe_divide()
    pass

def latihan_1_list():
    """
    Buat fungsi safe_list_get(my_list, index) yang:
    1. Mengambil element dari list pada index tertentu
    2. Menangani IndexError
    3. Return element atau None jika error
    """
    # TODO: Implementasikan fungsi safe_list_get()
    pass

# LATIHAN 2: MULTIPLE EXCEPTION HANDLING
print("=== LATIHAN 2: MULTIPLE EXCEPTION HANDLING ===")

def latihan_2():
    """
    Buat fungsi string_to_number(string_input) yang:
    1. Mengkonversi string ke integer
    2. Jika gagal, coba konversi ke float
    3. Jika tetap gagal, return 0
    4. Tangani ValueError dan TypeError
    """
    # TODO: Implementasikan fungsi string_to_number()
    pass

def latihan_2_dictionary():
    """
    Buat fungsi safe_dict_access(dictionary, keys) yang:
    1. Mengakses nested dictionary dengan list of keys
    2. Contoh: safe_dict_access({"a": {"b": 5}}, ["a", "b"]) -> 5
    3. Menangani KeyError dan TypeError
    4. Return value atau None jika error
    """
    # TODO: Implementasikan fungsi safe_dict_access()
    pass

# LATIHAN 3: FILE HANDLING WITH ERRORS
print("=== LATIHAN 3: FILE HANDLING WITH ERRORS ===")

def latihan_3_read():
    """
    Buat fungsi safe_file_read(filename) yang:
    1. Membaca file dan return isinya
    2. Menangani FileNotFoundError
    3. Menangani PermissionError
    4. Menangani UnicodeDecodeError
    5. Return content atau error message
    """
    # TODO: Implementasikan fungsi safe_file_read()
    pass

def latihan_3_write():
    """
    Buat fungsi safe_file_write(filename, content) yang:
    1. Menulis content ke file
    2. Menangani PermissionError
    3. Menangani OSError
    4. Return True jika berhasil, False jika gagal
    """
    # TODO: Implementasikan fungsi safe_file_write()
    pass

def latihan_3_json():
    """
    Buat fungsi safe_json_load(filename) yang:
    1. Membaca file JSON
    2. Menangani FileNotFoundError
    3. Menangani json.JSONDecodeError
    4. Return dictionary atau None jika error
    """
    # TODO: Import json module dan implementasikan fungsi
    pass

# LATIHAN 4: CUSTOM EXCEPTIONS
print("=== LATIHAN 4: CUSTOM EXCEPTIONS ===")

def latihan_4():
    """
    Buat custom exception classes:
    1. ValidationError (base exception)
    2. AgeValidationError (turunan ValidationError)
    3. EmailValidationError (turunan ValidationError)
    
    Kemudian buat fungsi validate_person(name, age, email) yang:
    - Raise AgeValidationError jika age < 0 atau > 120
    - Raise EmailValidationError jika email tidak valid
    - Raise ValidationError jika name kosong
    """
    # TODO: Definisikan custom exceptions dan fungsi validate_person()
    pass

# LATIHAN 5: CONTEXT MANAGERS
print("=== LATIHAN 5: CONTEXT MANAGERS ===")

def latihan_5():
    """
    Buat class FileManager yang bisa digunakan sebagai context manager:
    1. __enter__ method yang membuka file
    2. __exit__ method yang menutup file dan handle exceptions
    3. Method write() dan read()
    4. Proper error handling untuk file operations
    """
    # TODO: Implementasikan class FileManager
    pass

# LATIHAN 6: LOGGING ERRORS
print("=== LATIHAN 6: LOGGING ERRORS ===")

def latihan_6():
    """
    Setup logging system dan buat fungsi process_data(data_list) yang:
    1. Process setiap item dalam list
    2. Log info untuk item yang berhasil diprocess
    3. Log warning untuk item yang di-skip
    4. Log error untuk item yang menyebabkan exception
    5. Return list of processed items
    """
    # TODO: Setup logging dan implementasikan fungsi process_data()
    pass

# LATIHAN 7: EXCEPTION CHAINING
print("=== LATIHAN 7: EXCEPTION CHAINING ===")

def latihan_7():
    """
    Buat fungsi calculate_average(numbers) yang:
    1. Menerima list numbers
    2. Calculate average
    3. Jika terjadi TypeError, chain dengan ValueError yang informatif
    4. Jika terjadi ZeroDivisionError, chain dengan ValueError yang informatif
    """
    # TODO: Implementasikan fungsi calculate_average() dengan exception chaining
    pass

# LATIHAN 8: RETRY MECHANISM
print("=== LATIHAN 8: RETRY MECHANISM ===")

def latihan_8():
    """
    Buat decorator @retry yang:
    1. Retry fungsi jika terjadi exception
    2. Maximum 3 retries
    3. Exponential backoff (1s, 2s, 4s)
    4. Log setiap retry attempt
    5. Raise exception jika semua retries gagal
    """
    # TODO: Implementasikan decorator @retry
    pass

def latihan_8_test():
    """
    Buat fungsi unreliable_function() yang:
    1. Randomly raise exception (50% chance)
    2. Return success message jika berhasil
    3. Use @retry decorator
    """
    # TODO: Implementasikan unreliable_function dengan @retry
    pass

# LATIHAN 9: ERROR RECOVERY
print("=== LATIHAN 9: ERROR RECOVERY ===")

def latihan_9():
    """
    Buat class Calculator dengan error recovery:
    1. Method add(), subtract(), multiply(), divide()
    2. Jika divide by zero, return infinity
    3. Jika invalid input, return previous result
    4. Maintain operation history
    5. Method to get last valid result
    """
    # TODO: Implementasikan class Calculator dengan error recovery
    pass

# LATIHAN 10: COMPREHENSIVE ERROR HANDLING
print("=== LATIHAN 10: COMPREHENSIVE ERROR HANDLING ===")

def latihan_10():
    """
    Buat class DataProcessor yang:
    1. Process CSV data dengan error handling
    2. Validate setiap row
    3. Log errors ke file
    4. Skip invalid rows dan continue processing
    5. Generate summary report
    6. Use context manager untuk file handling
    
    Features:
    - Custom exceptions untuk different error types
    - Retry mechanism untuk network operations
    - Graceful degradation jika sebagian data corrupt
    """
    # TODO: Implementasikan comprehensive DataProcessor class
    pass

# BONUS LATIHAN: TESTING ERROR HANDLING
print("=== BONUS LATIHAN: TESTING ERROR HANDLING ===")

def bonus_latihan():
    """
    Buat unit tests untuk semua fungsi di atas:
    1. Test normal cases
    2. Test error cases
    3. Test edge cases
    4. Verify correct exceptions are raised
    5. Test exception messages
    """
    # TODO: Implementasikan unit tests menggunakan unittest module
    pass

# PANDUAN PENGERJAAN
print("\n" + "="*50)
print("📋 PANDUAN PENGERJAAN LATIHAN")
print("="*50)
print("1. Kerjakan latihan secara berurutan")
print("2. Test setiap fungsi yang dibuat")
print("3. Pastikan handle semua jenis error yang mungkin")
print("4. Gunakan logging untuk debugging")
print("5. Buat error messages yang informatif")
print("6. Gunakan type hints jika memungkinkan")
print("7. Dokumentasikan code dengan docstring")
print("8. Test dengan berbagai input termasuk edge cases")
print()
print("💡 TIPS:")
print("- Mulai dengan error handling yang simple")
print("- Gradually build complexity")
print("- Always test error paths")
print("- Use specific exceptions, bukan generic Exception")
print("- Log errors dengan context yang cukup")
print()
print("🚀 Selamat mengerjakan!")
print("Lihat solutions.py untuk referensi jawaban.")
print("="*50)