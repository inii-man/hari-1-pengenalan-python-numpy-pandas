"""
Modul 9: Solusi Error Handling
==============================

Solusi lengkap untuk latihan error handling dalam Python.
"""

import json
import logging
import time
import random
import csv
import io
import unittest
from functools import wraps
from typing import Any, List, Dict, Optional, Union
import traceback

# SOLUSI LATIHAN 1: BASIC ERROR HANDLING
print("=== SOLUSI LATIHAN 1: BASIC ERROR HANDLING ===")

def safe_input(prompt: str = "Masukkan angka: ") -> Optional[float]:
    """
    Meminta input angka dari user dengan error handling
    
    Args:
        prompt: Pesan prompt untuk user
        
    Returns:
        Angka yang diinput user atau None jika error
    """
    try:
        user_input = input(prompt)
        number = float(user_input)
        return number
    except ValueError:
        print(f"Error: '{user_input}' bukan angka yang valid")
        return None
    except KeyboardInterrupt:
        print("\nInput dibatalkan oleh user")
        return None
    except Exception as e:
        print(f"Error tidak terduga: {e}")
        return None

def safe_divide(a: Union[int, float], b: Union[int, float]) -> Union[float, str]:
    """
    Membagi a dengan b dengan error handling
    
    Args:
        a: Pembilang
        b: Penyebut
        
    Returns:
        Hasil pembagian atau pesan error
    """
    try:
        # Validasi tipe data
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Input harus berupa angka")
        
        result = a / b
        return result
        
    except ZeroDivisionError:
        return "Error: Tidak bisa membagi dengan nol"
    except TypeError as e:
        return f"Error: {e}"
    except Exception as e:
        return f"Error tidak terduga: {e}"

def safe_list_get(my_list: List[Any], index: int) -> Any:
    """
    Mengambil element dari list dengan error handling
    
    Args:
        my_list: List untuk diakses
        index: Index element yang ingin diambil
        
    Returns:
        Element pada index atau None jika error
    """
    try:
        if not isinstance(my_list, list):
            raise TypeError("Parameter pertama harus berupa list")
        
        if not isinstance(index, int):
            raise TypeError("Index harus berupa integer")
        
        return my_list[index]
        
    except IndexError:
        print(f"Error: Index {index} di luar range list (0-{len(my_list)-1})")
        return None
    except TypeError as e:
        print(f"Error: {e}")
        return None

# Test Latihan 1
print("Testing Latihan 1:")
print(f"safe_divide(10, 2) = {safe_divide(10, 2)}")
print(f"safe_divide(10, 0) = {safe_divide(10, 0)}")
print(f"safe_divide('10', 2) = {safe_divide('10', 2)}")

test_list = [1, 2, 3, 4, 5]
print(f"safe_list_get({test_list}, 2) = {safe_list_get(test_list, 2)}")
print(f"safe_list_get({test_list}, 10) = {safe_list_get(test_list, 10)}")

# SOLUSI LATIHAN 2: MULTIPLE EXCEPTION HANDLING
print("\n=== SOLUSI LATIHAN 2: MULTIPLE EXCEPTION HANDLING ===")

def string_to_number(string_input: str) -> Union[int, float]:
    """
    Mengkonversi string ke number dengan fallback mechanism
    
    Args:
        string_input: String yang akan dikonversi
        
    Returns:
        Integer, float, atau 0 jika gagal konversi
    """
    try:
        # Coba konversi ke integer dulu
        return int(string_input)
    except ValueError:
        try:
            # Jika gagal, coba konversi ke float
            return float(string_input)
        except ValueError:
            print(f"Warning: '{string_input}' tidak bisa dikonversi ke angka, return 0")
            return 0
    except TypeError:
        print(f"Error: Input harus berupa string, mendapat {type(string_input)}")
        return 0

def safe_dict_access(dictionary: Dict[str, Any], keys: List[str]) -> Any:
    """
    Mengakses nested dictionary dengan list of keys
    
    Args:
        dictionary: Dictionary untuk diakses
        keys: List of keys untuk navigasi nested dict
        
    Returns:
        Value yang ditemukan atau None jika error
    """
    try:
        if not isinstance(dictionary, dict):
            raise TypeError("Parameter pertama harus berupa dictionary")
        
        if not isinstance(keys, list):
            raise TypeError("Parameter kedua harus berupa list")
        
        current = dictionary
        for key in keys:
            current = current[key]
        
        return current
        
    except KeyError as e:
        print(f"Error: Key {e} tidak ditemukan")
        return None
    except TypeError as e:
        print(f"Error: {e}")
        return None
    except Exception as e:
        print(f"Error tidak terduga: {e}")
        return None

# Test Latihan 2
print("Testing Latihan 2:")
test_strings = ["123", "45.67", "hello", ""]
for s in test_strings:
    result = string_to_number(s)
    print(f"string_to_number('{s}') = {result} (type: {type(result).__name__})")

test_dict = {"a": {"b": {"c": 5}}, "x": [1, 2, 3]}
print(f"safe_dict_access(test_dict, ['a', 'b', 'c']) = {safe_dict_access(test_dict, ['a', 'b', 'c'])}")
print(f"safe_dict_access(test_dict, ['a', 'b', 'z']) = {safe_dict_access(test_dict, ['a', 'b', 'z'])}")

# SOLUSI LATIHAN 3: FILE HANDLING WITH ERRORS
print("\n=== SOLUSI LATIHAN 3: FILE HANDLING WITH ERRORS ===")

def safe_file_read(filename: str) -> Union[str, None]:
    """
    Membaca file dengan comprehensive error handling
    
    Args:
        filename: Nama file untuk dibaca
        
    Returns:
        Content file atau None jika error
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            return content
            
    except FileNotFoundError:
        print(f"Error: File '{filename}' tidak ditemukan")
        return None
    except PermissionError:
        print(f"Error: Tidak ada permission untuk membaca '{filename}'")
        return None
    except UnicodeDecodeError as e:
        print(f"Error: Tidak bisa decode file '{filename}' - {e}")
        return None
    except IsADirectoryError:
        print(f"Error: '{filename}' adalah directory, bukan file")
        return None
    except Exception as e:
        print(f"Error tidak terduga saat membaca '{filename}': {e}")
        return None

def safe_file_write(filename: str, content: str) -> bool:
    """
    Menulis content ke file dengan error handling
    
    Args:
        filename: Nama file untuk ditulis
        content: Content yang akan ditulis
        
    Returns:
        True jika berhasil, False jika gagal
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
            return True
            
    except PermissionError:
        print(f"Error: Tidak ada permission untuk menulis ke '{filename}'")
        return False
    except OSError as e:
        print(f"Error: OS error saat menulis '{filename}' - {e}")
        return False
    except Exception as e:
        print(f"Error tidak terduga saat menulis '{filename}': {e}")
        return False

def safe_json_load(filename: str) -> Optional[Dict[str, Any]]:
    """
    Membaca file JSON dengan error handling
    
    Args:
        filename: Nama file JSON
        
    Returns:
        Dictionary dari JSON atau None jika error
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
            return data
            
    except FileNotFoundError:
        print(f"Error: File JSON '{filename}' tidak ditemukan")
        return None
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format di '{filename}' - {e}")
        return None
    except PermissionError:
        print(f"Error: Tidak ada permission untuk membaca '{filename}'")
        return None
    except Exception as e:
        print(f"Error tidak terduga saat membaca JSON '{filename}': {e}")
        return None

# Test Latihan 3
print("Testing Latihan 3:")

# Create test files
test_content = "Ini adalah file test untuk error handling demo."
print(f"safe_file_write('test_file.txt', content) = {safe_file_write('test_file.txt', test_content)}")

content = safe_file_read('test_file.txt')
print(f"safe_file_read('test_file.txt') = '{content[:30]}...' (berhasil)")

content = safe_file_read('nonexistent.txt')
print(f"safe_file_read('nonexistent.txt') = {content}")

# Test JSON
test_json = {"name": "Alice", "age": 25, "city": "Jakarta"}
with open('test.json', 'w') as f:
    json.dump(test_json, f)

json_data = safe_json_load('test.json')
print(f"safe_json_load('test.json') = {json_data}")

json_data = safe_json_load('nonexistent.json')
print(f"safe_json_load('nonexistent.json') = {json_data}")

# SOLUSI LATIHAN 4: CUSTOM EXCEPTIONS
print("\n=== SOLUSI LATIHAN 4: CUSTOM EXCEPTIONS ===")

class ValidationError(Exception):
    """Base exception untuk validation errors"""
    def __init__(self, message: str, field: str = None):
        super().__init__(message)
        self.field = field

class AgeValidationError(ValidationError):
    """Exception untuk age validation errors"""
    def __init__(self, age: int):
        self.age = age
        message = f"Invalid age: {age}. Age must be between 0 and 120."
        super().__init__(message, "age")

class EmailValidationError(ValidationError):
    """Exception untuk email validation errors"""
    def __init__(self, email: str):
        self.email = email
        message = f"Invalid email format: {email}"
        super().__init__(message, "email")

def validate_person(name: str, age: int, email: str) -> Dict[str, Any]:
    """
    Validasi data person dengan custom exceptions
    
    Args:
        name: Nama person
        age: Umur person
        email: Email person
        
    Returns:
        Dictionary person jika valid
        
    Raises:
        ValidationError: Jika name kosong
        AgeValidationError: Jika age tidak valid
        EmailValidationError: Jika email tidak valid
    """
    # Validate name
    if not name or not name.strip():
        raise ValidationError("Name cannot be empty", "name")
    
    # Validate age
    if not isinstance(age, int) or age < 0 or age > 120:
        raise AgeValidationError(age)
    
    # Validate email
    if not isinstance(email, str) or "@" not in email or "." not in email.split("@")[-1]:
        raise EmailValidationError(email)
    
    return {
        "name": name.strip(),
        "age": age,
        "email": email.strip().lower()
    }

# Test Latihan 4
print("Testing Latihan 4:")

test_cases = [
    ("Alice", 25, "alice@email.com"),  # Valid
    ("", 30, "test@email.com"),  # Invalid name
    ("Bob", -5, "bob@email.com"),  # Invalid age
    ("Charlie", 200, "charlie@email.com"),  # Invalid age
    ("Diana", 25, "invalid-email"),  # Invalid email
]

for name, age, email in test_cases:
    try:
        person = validate_person(name, age, email)
        print(f"✅ Valid person: {person}")
    except ValidationError as e:
        print(f"❌ Validation failed for ({name}, {age}, {email}): {e}")

# SOLUSI LATIHAN 5: CONTEXT MANAGERS
print("\n=== SOLUSI LATIHAN 5: CONTEXT MANAGERS ===")

class FileManager:
    """File manager dengan context manager dan error handling"""
    
    def __init__(self, filename: str, mode: str = 'r'):
        self.filename = filename
        self.mode = mode
        self.file = None
        self.opened = False
    
    def __enter__(self):
        """Open file saat memasuki context"""
        try:
            self.file = open(self.filename, self.mode, encoding='utf-8')
            self.opened = True
            print(f"File '{self.filename}' opened successfully")
            return self
        except Exception as e:
            print(f"Failed to open file '{self.filename}': {e}")
            raise
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Close file saat keluar context"""
        if self.file and not self.file.closed:
            self.file.close()
            self.opened = False
            print(f"File '{self.filename}' closed")
        
        if exc_type:
            print(f"Exception occurred: {exc_type.__name__}: {exc_val}")
            # Return False to propagate exception
            return False
        
        return True
    
    def read(self) -> str:
        """Read file content"""
        if not self.opened or not self.file:
            raise RuntimeError("File not opened")
        
        try:
            return self.file.read()
        except Exception as e:
            print(f"Error reading file: {e}")
            raise
    
    def write(self, content: str) -> None:
        """Write content to file"""
        if not self.opened or not self.file:
            raise RuntimeError("File not opened")
        
        if 'w' not in self.mode and 'a' not in self.mode:
            raise RuntimeError("File not opened in write mode")
        
        try:
            self.file.write(content)
            self.file.flush()  # Ensure data is written
        except Exception as e:
            print(f"Error writing to file: {e}")
            raise

# Test Latihan 5
print("Testing Latihan 5:")

# Test successful file operations
try:
    with FileManager('test_context.txt', 'w') as fm:
        fm.write('Hello from FileManager!')
        fm.write('\nSecond line.')
    
    with FileManager('test_context.txt', 'r') as fm:
        content = fm.read()
        print(f"File content: {content}")
        
except Exception as e:
    print(f"File operation failed: {e}")

# Test file error
try:
    with FileManager('nonexistent_dir/file.txt', 'r') as fm:
        content = fm.read()
except Exception as e:
    print(f"Expected error: {e}")

# SOLUSI LATIHAN 6: LOGGING ERRORS
print("\n=== SOLUSI LATIHAN 6: LOGGING ERRORS ===")

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('error_handling.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger('ErrorHandling')

def process_data(data_list: List[Any]) -> List[Any]:
    """
    Process list data dengan comprehensive logging
    
    Args:
        data_list: List data untuk diprocess
        
    Returns:
        List of successfully processed items
    """
    processed_items = []
    
    logger.info(f"Starting to process {len(data_list)} items")
    
    for i, item in enumerate(data_list):
        try:
            # Simulate processing logic
            if item is None:
                logger.warning(f"Item {i}: Skipping None value")
                continue
            
            if isinstance(item, str) and not item.strip():
                logger.warning(f"Item {i}: Skipping empty string")
                continue
            
            if isinstance(item, (int, float)) and item < 0:
                logger.warning(f"Item {i}: Negative number {item}, converting to absolute")
                processed_item = abs(item)
            elif isinstance(item, str):
                processed_item = item.strip().title()
            else:
                processed_item = item
            
            processed_items.append(processed_item)
            logger.info(f"Item {i}: Successfully processed '{item}' -> '{processed_item}'")
            
        except Exception as e:
            logger.error(f"Item {i}: Failed to process '{item}' - {e}", exc_info=True)
            continue
    
    logger.info(f"Processing completed. {len(processed_items)}/{len(data_list)} items processed successfully")
    return processed_items

# Test Latihan 6
print("Testing Latihan 6:")

test_data = [
    "hello world",
    42,
    -10,
    None,
    "",
    "  python  ",
    3.14,
    [],  # This might cause an error
]

processed = process_data(test_data)
print(f"Processed data: {processed}")

# SOLUSI LATIHAN 7: EXCEPTION CHAINING
print("\n=== SOLUSI LATIHAN 7: EXCEPTION CHAINING ===")

def calculate_average(numbers: List[Union[int, float]]) -> float:
    """
    Calculate average dengan exception chaining
    
    Args:
        numbers: List of numbers
        
    Returns:
        Average of numbers
        
    Raises:
        ValueError: Chained dari berbagai underlying errors
    """
    try:
        # Validate input type
        if not isinstance(numbers, list):
            raise TypeError(f"Expected list, got {type(numbers).__name__}")
        
        # Check for empty list
        if len(numbers) == 0:
            raise ZeroDivisionError("Cannot calculate average of empty list")
        
        # Calculate sum (this might raise TypeError for non-numeric items)
        total = sum(numbers)
        average = total / len(numbers)
        
        return average
        
    except TypeError as e:
        # Chain the TypeError with a more descriptive ValueError
        raise ValueError(f"Invalid data types in numbers list: {e}") from e
    except ZeroDivisionError as e:
        # Chain the ZeroDivisionError with a more descriptive ValueError  
        raise ValueError(f"Cannot calculate average: {e}") from e
    except Exception as e:
        # Chain any other unexpected exceptions
        raise ValueError(f"Unexpected error calculating average: {e}") from e

# Test Latihan 7
print("Testing Latihan 7:")

test_cases = [
    [1, 2, 3, 4, 5],  # Valid
    [],  # Empty list
    [1, 2, "three", 4],  # Mixed types
    "not a list",  # Wrong type
]

for test_case in test_cases:
    try:
        avg = calculate_average(test_case)
        print(f"✅ Average of {test_case}: {avg}")
    except ValueError as e:
        print(f"❌ Error calculating average of {test_case}: {e}")
        if e.__cause__:
            print(f"   Caused by: {e.__cause__}")

# SOLUSI LATIHAN 8: RETRY MECHANISM
print("\n=== SOLUSI LATIHAN 8: RETRY MECHANISM ===")

def retry(max_retries: int = 3, backoff_factor: float = 1, exceptions: tuple = (Exception,)):
    """
    Decorator untuk retry mechanism dengan exponential backoff
    
    Args:
        max_retries: Maximum number of retries
        backoff_factor: Factor untuk exponential backoff
        exceptions: Tuple of exceptions yang akan di-retry
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            
            for attempt in range(max_retries + 1):  # +1 untuk initial attempt
                try:
                    result = func(*args, **kwargs)
                    if attempt > 0:
                        logger.info(f"Function {func.__name__} succeeded on attempt {attempt + 1}")
                    return result
                    
                except exceptions as e:
                    last_exception = e
                    
                    if attempt == max_retries:
                        # Last attempt, re-raise
                        logger.error(f"Function {func.__name__} failed after {max_retries + 1} attempts")
                        raise e
                    
                    wait_time = backoff_factor * (2 ** attempt)
                    logger.warning(f"Function {func.__name__} failed on attempt {attempt + 1}: {e}")
                    logger.info(f"Retrying in {wait_time} seconds...")
                    time.sleep(wait_time)
            
            # This should never be reached, but just in case
            raise last_exception
            
        return wrapper
    return decorator

@retry(max_retries=3, backoff_factor=0.5)
def unreliable_function():
    """
    Fungsi yang randomly raise exception untuk testing retry
    
    Returns:
        Success message jika berhasil
        
    Raises:
        ConnectionError: 70% chance of failure
    """
    if random.random() < 0.7:  # 70% chance of failure
        raise ConnectionError("Simulated network failure")
    
    return "Success: Operation completed successfully"

# Test Latihan 8
print("Testing Latihan 8:")

try:
    result = unreliable_function()
    print(f"Final result: {result}")
except Exception as e:
    print(f"All retries failed: {e}")

# SOLUSI LATIHAN 9: ERROR RECOVERY
print("\n=== SOLUSI LATIHAN 9: ERROR RECOVERY ===")

class Calculator:
    """Calculator dengan error recovery capabilities"""
    
    def __init__(self):
        self.result = 0
        self.history = []
        self.last_valid_result = 0
    
    def _record_operation(self, operation: str, operand: Union[int, float], result: Union[int, float]):
        """Record operation dalam history"""
        self.history.append({
            'operation': operation,
            'operand': operand,
            'result': result,
            'previous_result': self.result
        })
        self.result = result
        self.last_valid_result = result
    
    def add(self, value: Union[int, float]) -> Union[int, float]:
        """Addition dengan error recovery"""
        try:
            if not isinstance(value, (int, float)):
                raise TypeError(f"Expected number, got {type(value).__name__}")
            
            new_result = self.result + value
            self._record_operation('add', value, new_result)
            return self.result
            
        except Exception as e:
            logger.error(f"Error in add({value}): {e}")
            print(f"Error in addition, returning previous result: {self.result}")
            return self.result
    
    def subtract(self, value: Union[int, float]) -> Union[int, float]:
        """Subtraction dengan error recovery"""
        try:
            if not isinstance(value, (int, float)):
                raise TypeError(f"Expected number, got {type(value).__name__}")
            
            new_result = self.result - value
            self._record_operation('subtract', value, new_result)
            return self.result
            
        except Exception as e:
            logger.error(f"Error in subtract({value}): {e}")
            print(f"Error in subtraction, returning previous result: {self.result}")
            return self.result
    
    def multiply(self, value: Union[int, float]) -> Union[int, float]:
        """Multiplication dengan error recovery"""
        try:
            if not isinstance(value, (int, float)):
                raise TypeError(f"Expected number, got {type(value).__name__}")
            
            new_result = self.result * value
            self._record_operation('multiply', value, new_result)
            return self.result
            
        except Exception as e:
            logger.error(f"Error in multiply({value}): {e}")
            print(f"Error in multiplication, returning previous result: {self.result}")
            return self.result
    
    def divide(self, value: Union[int, float]) -> Union[int, float]:
        """Division dengan error recovery"""
        try:
            if not isinstance(value, (int, float)):
                raise TypeError(f"Expected number, got {type(value).__name__}")
            
            if value == 0:
                print("Warning: Division by zero, returning infinity")
                new_result = float('inf') if self.result >= 0 else float('-inf')
            else:
                new_result = self.result / value
            
            self._record_operation('divide', value, new_result)
            return self.result
            
        except Exception as e:
            logger.error(f"Error in divide({value}): {e}")
            print(f"Error in division, returning previous result: {self.result}")
            return self.result
    
    def get_last_valid_result(self) -> Union[int, float]:
        """Get last valid computation result"""
        return self.last_valid_result
    
    def get_history(self) -> List[Dict[str, Any]]:
        """Get operation history"""
        return self.history.copy()
    
    def reset(self):
        """Reset calculator"""
        self.result = 0
        self.last_valid_result = 0
        self.history = []

# Test Latihan 9
print("Testing Latihan 9:")

calc = Calculator()
print(f"Initial result: {calc.result}")

print(f"Add 10: {calc.add(10)}")
print(f"Multiply by 2: {calc.multiply(2)}")
print(f"Divide by 0: {calc.divide(0)}")  # Should return infinity
print(f"Add invalid input: {calc.add('invalid')}")  # Should return previous result
print(f"Subtract 5: {calc.subtract(5)}")

print(f"\nLast valid result: {calc.get_last_valid_result()}")
print(f"History: {calc.get_history()}")

# SOLUSI LATIHAN 10: COMPREHENSIVE ERROR HANDLING
print("\n=== SOLUSI LATIHAN 10: COMPREHENSIVE ERROR HANDLING ===")

class DataError(Exception):
    """Base exception untuk data processing errors"""
    pass

class ValidationError(DataError):
    """Exception untuk data validation errors"""
    pass

class ProcessingError(DataError):
    """Exception untuk data processing errors"""
    pass

class DataProcessor:
    """Comprehensive data processor dengan advanced error handling"""
    
    def __init__(self, log_file: str = 'data_processor.log'):
        self.log_file = log_file
        self.setup_logging()
        self.processed_count = 0
        self.error_count = 0
        self.skipped_count = 0
        self.errors = []
    
    def setup_logging(self):
        """Setup logging configuration"""
        self.logger = logging.getLogger(f'DataProcessor_{id(self)}')
        self.logger.setLevel(logging.INFO)
        
        # File handler
        file_handler = logging.FileHandler(self.log_file)
        file_handler.setLevel(logging.INFO)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.WARNING)
        
        # Formatter
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
    
    def __enter__(self):
        """Context manager entry"""
        self.logger.info("Starting data processing session")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.generate_summary_report()
        
        if exc_type:
            self.logger.error(f"Session ended with exception: {exc_type.__name__}: {exc_val}")
        else:
            self.logger.info("Data processing session completed successfully")
        
        return False  # Don't suppress exceptions
    
    def validate_row(self, row: Dict[str, Any], row_number: int) -> Dict[str, Any]:
        """
        Validate single row dengan custom validation logic
        
        Args:
            row: Row data untuk divalidasi
            row_number: Row number untuk logging
            
        Returns:
            Validated row data
            
        Raises:
            ValidationError: Jika validation gagal
        """
        try:
            validated_row = {}
            
            # Required fields
            required_fields = ['name', 'age', 'email']
            for field in required_fields:
                if field not in row or not row[field]:
                    raise ValidationError(f"Missing required field: {field}")
                validated_row[field] = row[field]
            
            # Age validation
            try:
                age = int(validated_row['age'])
                if age < 0 or age > 120:
                    raise ValidationError(f"Invalid age: {age}")
                validated_row['age'] = age
            except ValueError:
                raise ValidationError(f"Age must be a number: {validated_row['age']}")
            
            # Email validation
            email = validated_row['email'].strip().lower()
            if '@' not in email or '.' not in email.split('@')[-1]:
                raise ValidationError(f"Invalid email format: {email}")
            validated_row['email'] = email
            
            # Name cleanup
            validated_row['name'] = validated_row['name'].strip().title()
            
            return validated_row
            
        except ValidationError:
            raise
        except Exception as e:
            raise ValidationError(f"Unexpected validation error: {e}") from e
    
    @retry(max_retries=2, backoff_factor=0.1, exceptions=(ConnectionError, ProcessingError))
    def process_row(self, row: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process single row dengan retry mechanism
        
        Args:
            row: Row data untuk diprocess
            
        Returns:
            Processed row data
        """
        # Simulate network operation yang bisa gagal
        if random.random() < 0.1:  # 10% chance of network error
            raise ConnectionError("Simulated network error during processing")
        
        # Add computed fields
        processed_row = row.copy()
        processed_row['processed_at'] = time.strftime('%Y-%m-%d %H:%M:%S')
        processed_row['name_length'] = len(row['name'])
        processed_row['age_group'] = 'adult' if row['age'] >= 18 else 'minor'
        
        return processed_row
    
    def process_csv_data(self, csv_data: str) -> List[Dict[str, Any]]:
        """
        Process CSV data dengan comprehensive error handling
        
        Args:
            csv_data: Raw CSV data sebagai string
            
        Returns:
            List of successfully processed rows
        """
        processed_rows = []
        
        try:
            # Parse CSV
            csv_reader = csv.DictReader(io.StringIO(csv_data))
            
            for row_number, row in enumerate(csv_reader, 1):
                try:
                    # Validate row
                    validated_row = self.validate_row(row, row_number)
                    self.logger.info(f"Row {row_number}: Validation successful")
                    
                    # Process row
                    processed_row = self.process_row(validated_row)
                    processed_rows.append(processed_row)
                    self.processed_count += 1
                    
                    self.logger.info(f"Row {row_number}: Processing successful")
                    
                except ValidationError as e:
                    self.error_count += 1
                    error_info = {
                        'row_number': row_number,
                        'error_type': 'ValidationError',
                        'error_message': str(e),
                        'row_data': row
                    }
                    self.errors.append(error_info)
                    self.logger.warning(f"Row {row_number}: Validation failed - {e}")
                    continue
                    
                except (ConnectionError, ProcessingError) as e:
                    self.error_count += 1
                    error_info = {
                        'row_number': row_number,
                        'error_type': type(e).__name__,
                        'error_message': str(e),
                        'row_data': row
                    }
                    self.errors.append(error_info)
                    self.logger.error(f"Row {row_number}: Processing failed - {e}")
                    continue
                    
                except Exception as e:
                    self.error_count += 1
                    error_info = {
                        'row_number': row_number,
                        'error_type': 'UnexpectedError',
                        'error_message': str(e),
                        'row_data': row
                    }
                    self.errors.append(error_info)
                    self.logger.error(f"Row {row_number}: Unexpected error - {e}", exc_info=True)
                    continue
            
        except Exception as e:
            self.logger.error(f"Critical error processing CSV data: {e}", exc_info=True)
            raise ProcessingError(f"Failed to process CSV data: {e}") from e
        
        return processed_rows
    
    def generate_summary_report(self) -> Dict[str, Any]:
        """Generate summary report dari processing session"""
        total_rows = self.processed_count + self.error_count + self.skipped_count
        success_rate = (self.processed_count / total_rows * 100) if total_rows > 0 else 0
        
        summary = {
            'total_rows': total_rows,
            'processed_successfully': self.processed_count,
            'errors': self.error_count,
            'skipped': self.skipped_count,
            'success_rate': f"{success_rate:.2f}%",
            'error_details': self.errors
        }
        
        self.logger.info(f"Processing Summary: {summary}")
        return summary

# Test Latihan 10
print("Testing Latihan 10:")

# Sample CSV data dengan beberapa error cases
sample_csv = """name,age,email
Alice Johnson,25,alice@email.com
Bob Smith,30,bob@email.com
Charlie Brown,-5,charlie@email.com
Diana Prince,abc,diana@email.com
Eve Wilson,35,invalid-email
Frank Miller,45,frank@email.com
,28,missing-name@email.com
Grace Lee,22,grace@email.com"""

# Process data menggunakan DataProcessor
try:
    with DataProcessor('comprehensive_processor.log') as processor:
        processed_data = processor.process_csv_data(sample_csv)
        
        print(f"\nProcessed {len(processed_data)} rows successfully:")
        for row in processed_data:
            print(f"  - {row['name']} ({row['age']}) - {row['email']}")
        
        # Generate and display summary
        summary = processor.generate_summary_report()
        print(f"\nProcessing Summary:")
        print(f"  Total rows: {summary['total_rows']}")
        print(f"  Successful: {summary['processed_successfully']}")
        print(f"  Errors: {summary['errors']}")
        print(f"  Success rate: {summary['success_rate']}")
        
        if summary['error_details']:
            print(f"\nError Details:")
            for error in summary['error_details']:
                print(f"  Row {error['row_number']}: {error['error_type']} - {error['error_message']}")

except Exception as e:
    print(f"Critical processing error: {e}")

# BONUS: UNIT TESTS
print("\n=== BONUS: UNIT TESTS ===")

class TestErrorHandling(unittest.TestCase):
    """Unit tests untuk error handling functions"""
    
    def test_safe_divide_success(self):
        """Test successful division"""
        result = safe_divide(10, 2)
        self.assertEqual(result, 5.0)
    
    def test_safe_divide_zero_error(self):
        """Test division by zero"""
        result = safe_divide(10, 0)
        self.assertEqual(result, "Error: Tidak bisa membagi dengan nol")
    
    def test_safe_divide_type_error(self):
        """Test division with invalid types"""
        result = safe_divide("10", 2)
        self.assertIn("Error:", str(result))
    
    def test_safe_list_get_success(self):
        """Test successful list access"""
        test_list = [1, 2, 3, 4, 5]
        result = safe_list_get(test_list, 2)
        self.assertEqual(result, 3)
    
    def test_safe_list_get_index_error(self):
        """Test list access with invalid index"""
        test_list = [1, 2, 3]
        result = safe_list_get(test_list, 10)
        self.assertIsNone(result)
    
    def test_string_to_number_int(self):
        """Test string to integer conversion"""
        result = string_to_number("123")
        self.assertEqual(result, 123)
        self.assertIsInstance(result, int)
    
    def test_string_to_number_float(self):
        """Test string to float conversion"""
        result = string_to_number("123.45")
        self.assertEqual(result, 123.45)
        self.assertIsInstance(result, float)
    
    def test_string_to_number_invalid(self):
        """Test string to number with invalid input"""
        result = string_to_number("invalid")
        self.assertEqual(result, 0)
    
    def test_validate_person_success(self):
        """Test successful person validation"""
        person = validate_person("Alice", 25, "alice@email.com")
        expected = {"name": "Alice", "age": 25, "email": "alice@email.com"}
        self.assertEqual(person, expected)
    
    def test_validate_person_age_error(self):
        """Test person validation with invalid age"""
        with self.assertRaises(AgeValidationError):
            validate_person("Alice", -5, "alice@email.com")
    
    def test_validate_person_email_error(self):
        """Test person validation with invalid email"""
        with self.assertRaises(EmailValidationError):
            validate_person("Alice", 25, "invalid-email")
    
    def test_calculate_average_success(self):
        """Test successful average calculation"""
        result = calculate_average([1, 2, 3, 4, 5])
        self.assertEqual(result, 3.0)
    
    def test_calculate_average_empty_list(self):
        """Test average calculation with empty list"""
        with self.assertRaises(ValueError) as cm:
            calculate_average([])
        self.assertIn("Cannot calculate average", str(cm.exception))
    
    def test_calculate_average_invalid_types(self):
        """Test average calculation with invalid types"""
        with self.assertRaises(ValueError) as cm:
            calculate_average([1, 2, "three", 4])
        self.assertIn("Invalid data types", str(cm.exception))

def run_unit_tests():
    """Run unit tests untuk error handling"""
    print("Running unit tests...")
    
    # Create test suite
    suite = unittest.TestLoader().loadTestsFromTestCase(TestErrorHandling)
    
    # Run tests dengan detailed output
    runner = unittest.TextTestRunner(verbosity=2, stream=io.StringIO())
    result = runner.run(suite)
    
    # Print summary
    total_tests = result.testsRun
    failures = len(result.failures)
    errors = len(result.errors)
    success = total_tests - failures - errors
    
    print(f"\nUnit Test Summary:")
    print(f"  Total tests: {total_tests}")
    print(f"  Successful: {success}")
    print(f"  Failures: {failures}")
    print(f"  Errors: {errors}")
    print(f"  Success rate: {success/total_tests*100:.1f}%")
    
    if result.failures:
        print(f"\nFailures:")
        for test, traceback in result.failures:
            print(f"  - {test}: {traceback}")
    
    if result.errors:
        print(f"\nErrors:")
        for test, traceback in result.errors:
            print(f"  - {test}: {traceback}")

# Run unit tests
run_unit_tests()

print("\n" + "="*50)
print("✅ Semua solusi error handling selesai!")
print("📋 Log files telah dibuat:")
print("   - error_demo.log")
print("   - error_handling.log") 
print("   - data_processor.log")
print("   - comprehensive_processor.log")
print()
print("🎯 Key Concepts Covered:")
print("1. Basic try-except-finally")
print("2. Multiple exception handling")
print("3. Custom exceptions")
print("4. Exception chaining")
print("5. Context managers")
print("6. Logging errors")
print("7. Retry mechanisms")
print("8. Error recovery patterns")
print("9. Comprehensive error handling")
print("10. Unit testing error cases")
print("="*50)