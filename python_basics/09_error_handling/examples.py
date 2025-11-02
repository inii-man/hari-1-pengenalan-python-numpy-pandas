"""
Modul 9: Contoh Error Handling
==============================

File ini berisi contoh-contoh error handling dalam Python.
"""

print("=== MODUL 9: ERROR HANDLING ===\n")

import sys
import traceback
import logging
from datetime import datetime

# 1. TYPES OF ERRORS
print("1. TYPES OF ERRORS")
print("-" * 18)

# Syntax Errors (akan menyebabkan program tidak bisa dijalankan)
print("Syntax Errors - akan dicatch saat parsing:")
print("# if True  # Missing colon")
print("# print('Hello'  # Missing closing parenthesis")

# Runtime Errors (terjadi saat program berjalan)
print("\nRuntime Errors - terjadi saat execution:")

# ZeroDivisionError
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"ZeroDivisionError: {e}")

# NameError
try:
    print(undefined_variable)
except NameError as e:
    print(f"NameError: {e}")

# IndexError
try:
    my_list = [1, 2, 3]
    print(my_list[10])
except IndexError as e:
    print(f"IndexError: {e}")

# KeyError
try:
    my_dict = {"name": "Alice", "age": 25}
    print(my_dict["salary"])
except KeyError as e:
    print(f"KeyError: {e}")

# TypeError
try:
    result = "hello" + 5
except TypeError as e:
    print(f"TypeError: {e}")

# ValueError
try:
    number = int("hello")
except ValueError as e:
    print(f"ValueError: {e}")

# 2. BASIC TRY-EXCEPT
print("\n2. BASIC TRY-EXCEPT")
print("-" * 19)

def safe_division(a, b):
    """Pembagian yang aman dengan error handling"""
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        print("Error: Tidak bisa membagi dengan nol!")
        return None

# Test safe division
print("Testing safe division:")
print(f"10 / 2 = {safe_division(10, 2)}")
print(f"10 / 0 = {safe_division(10, 0)}")

def safe_list_access(my_list, index):
    """Akses list yang aman"""
    try:
        return my_list[index]
    except IndexError:
        print(f"Error: Index {index} tidak ada dalam list")
        return None

# Test safe list access
test_list = [1, 2, 3, 4, 5]
print(f"\nTesting safe list access:")
print(f"Index 2: {safe_list_access(test_list, 2)}")
print(f"Index 10: {safe_list_access(test_list, 10)}")

# 3. MULTIPLE EXCEPTION HANDLING
print("\n3. MULTIPLE EXCEPTION HANDLING")
print("-" * 31)

def safe_calculation(expression):
    """Evaluasi expression dengan multiple exception handling"""
    try:
        # Evaluasi expression (HATI-HATI: eval() berbahaya dalam production!)
        result = eval(expression)
        return result
    except ZeroDivisionError:
        return "Error: Pembagian dengan nol"
    except NameError:
        return "Error: Variable tidak terdefinisi"
    except SyntaxError:
        return "Error: Syntax tidak valid"
    except Exception as e:
        return f"Error tidak terduga: {e}"

# Test multiple exceptions
print("Testing multiple exception handling:")
expressions = [
    "10 + 5",
    "10 / 0", 
    "undefined_var + 5",
    "10 + + 5",
    "10 / (5 - 5)"
]

for expr in expressions:
    result = safe_calculation(expr)
    print(f"'{expr}' = {result}")

# 4. EXCEPTION HIERARCHY
print("\n4. EXCEPTION HIERARCHY")
print("-" * 22)

def demonstrate_exception_hierarchy():
    """Demonstrasi hierarchy exception"""
    print("Exception hierarchy demonstration:")
    
    # Catch specific exceptions first, then general
    test_cases = [
        lambda: 10 / 0,  # ZeroDivisionError
        lambda: [1, 2][5],  # IndexError
        lambda: int("abc"),  # ValueError
        lambda: open("nonexistent.txt")  # FileNotFoundError
    ]
    
    for i, test_func in enumerate(test_cases, 1):
        try:
            result = test_func()
            print(f"Test {i}: Success - {result}")
        except ZeroDivisionError:
            print(f"Test {i}: Caught ZeroDivisionError")
        except IndexError:
            print(f"Test {i}: Caught IndexError")
        except ValueError:
            print(f"Test {i}: Caught ValueError")
        except FileNotFoundError:
            print(f"Test {i}: Caught FileNotFoundError")
        except Exception as e:
            print(f"Test {i}: Caught general Exception - {e}")

demonstrate_exception_hierarchy()

# 5. ELSE AND FINALLY CLAUSES
print("\n5. ELSE AND FINALLY CLAUSES")
print("-" * 27)

def file_operation_demo(filename, operation="read"):
    """Demonstrasi else dan finally dengan file operations"""
    file_handle = None
    
    try:
        print(f"Trying to {operation} file: {filename}")
        
        if operation == "read":
            file_handle = open(filename, "r")
            content = file_handle.read()
            print(f"File content length: {len(content)} characters")
        elif operation == "write":
            file_handle = open(filename, "w")
            file_handle.write("Hello from Python!")
            print("Data written successfully")
            
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
    except PermissionError:
        print(f"Error: No permission to access '{filename}'")
    except Exception as e:
        print(f"Unexpected error: {e}")
    else:
        # Dijalankan jika tidak ada exception
        print("Operation completed successfully!")
    finally:
        # Selalu dijalankan, untuk cleanup
        if file_handle and not file_handle.closed:
            file_handle.close()
            print("File handle closed")
        print("Cleanup completed")

# Test else and finally
print("Creating test file first:")
with open("test_file.txt", "w") as f:
    f.write("This is a test file for error handling demo.")

print("\nTesting successful file read:")
file_operation_demo("test_file.txt", "read")

print("\nTesting file not found:")
file_operation_demo("nonexistent.txt", "read")

# 6. RAISING EXCEPTIONS
print("\n6. RAISING EXCEPTIONS")
print("-" * 21)

def validate_age(age):
    """Validasi umur dengan custom exception raising"""
    if not isinstance(age, int):
        raise TypeError("Age must be an integer")
    
    if age < 0:
        raise ValueError("Age cannot be negative")
    
    if age > 150:
        raise ValueError("Age cannot be more than 150")
    
    return True

def validate_email(email):
    """Validasi email sederhana"""
    if not isinstance(email, str):
        raise TypeError("Email must be a string")
    
    if "@" not in email:
        raise ValueError("Email must contain @ symbol")
    
    if "." not in email.split("@")[1]:
        raise ValueError("Email domain must contain a dot")
    
    return True

# Test raising exceptions
print("Testing exception raising:")

test_ages = [25, -5, 200, "twenty", 30.5]
for age in test_ages:
    try:
        validate_age(age)
        print(f"Age {age}: Valid")
    except (TypeError, ValueError) as e:
        print(f"Age {age}: Invalid - {e}")

test_emails = ["alice@email.com", "invalid-email", "user@domain", "user@.com"]
for email in test_emails:
    try:
        validate_email(email)
        print(f"Email '{email}': Valid")
    except (TypeError, ValueError) as e:
        print(f"Email '{email}': Invalid - {e}")

# 7. CUSTOM EXCEPTIONS
print("\n7. CUSTOM EXCEPTIONS")
print("-" * 20)

# Define custom exceptions
class BankAccountError(Exception):
    """Base exception untuk bank account errors"""
    pass

class InsufficientFundsError(BankAccountError):
    """Exception untuk saldo tidak cukup"""
    def __init__(self, current_balance, attempted_amount):
        self.current_balance = current_balance
        self.attempted_amount = attempted_amount
        message = f"Insufficient funds. Balance: {current_balance}, Attempted: {attempted_amount}"
        super().__init__(message)

class InvalidAccountError(BankAccountError):
    """Exception untuk account tidak valid"""
    pass

class BankAccount:
    """Simple bank account dengan custom exceptions"""
    
    def __init__(self, account_number, initial_balance=0):
        if not isinstance(account_number, str) or len(account_number) < 5:
            raise InvalidAccountError("Account number must be string with at least 5 characters")
        
        self.account_number = account_number
        self.balance = initial_balance
    
    def withdraw(self, amount):
        """Tarik uang dengan validation"""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        
        self.balance -= amount
        return self.balance
    
    def deposit(self, amount):
        """Setor uang dengan validation"""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        
        self.balance += amount
        return self.balance

# Test custom exceptions
print("Testing custom exceptions:")

try:
    # Test invalid account
    account = BankAccount("123")  # Too short
except InvalidAccountError as e:
    print(f"Account creation failed: {e}")

try:
    # Valid account
    account = BankAccount("ACC12345", 1000)
    print(f"Account created successfully. Balance: {account.balance}")
    
    # Test valid operations
    account.deposit(500)
    print(f"After deposit: {account.balance}")
    
    account.withdraw(200)
    print(f"After withdrawal: {account.balance}")
    
    # Test insufficient funds
    account.withdraw(2000)
    
except InsufficientFundsError as e:
    print(f"Withdrawal failed: {e}")
    print(f"Current balance: {e.current_balance}")
    print(f"Attempted amount: {e.attempted_amount}")
except ValueError as e:
    print(f"Invalid amount: {e}")

# 8. EXCEPTION CHAINING
print("\n8. EXCEPTION CHAINING")
print("-" * 21)

def process_user_data(user_data):
    """Process user data dengan exception chaining"""
    try:
        # Simulate data processing
        user_id = user_data["id"]
        name = user_data["name"]
        age = int(user_data["age"])
        
        # Simulate validation
        if age < 0:
            raise ValueError("Age cannot be negative")
        
        return {"processed": True, "user_id": user_id, "name": name, "age": age}
        
    except KeyError as e:
        # Chain the exception
        raise ValueError(f"Missing required field: {e}") from e
    except ValueError as e:
        # Re-raise with additional context
        raise ValueError(f"Data validation failed: {e}") from e
    except Exception as e:
        # Chain unexpected exceptions
        raise RuntimeError("Failed to process user data") from e

# Test exception chaining
print("Testing exception chaining:")

test_data = [
    {"id": 1, "name": "Alice", "age": "25"},  # Valid
    {"id": 2, "name": "Bob"},  # Missing age
    {"id": 3, "name": "Charlie", "age": "invalid"},  # Invalid age
    {"id": 4, "name": "Diana", "age": "-5"}  # Negative age
]

for data in test_data:
    try:
        result = process_user_data(data)
        print(f"✅ Processed: {result}")
    except ValueError as e:
        print(f"❌ Validation Error: {e}")
        print(f"   Caused by: {e.__cause__}")
    except RuntimeError as e:
        print(f"❌ Runtime Error: {e}")

# 9. DEBUGGING WITH TRACEBACK
print("\n9. DEBUGGING WITH TRACEBACK")
print("-" * 27)

def function_a():
    """Function A yang memanggil function B"""
    print("Entering function_a")
    function_b()

def function_b():
    """Function B yang memanggil function C"""
    print("Entering function_b")
    function_c()

def function_c():
    """Function C yang menyebabkan error"""
    print("Entering function_c")
    # Intentional error
    result = 10 / 0
    return result

def demonstrate_traceback():
    """Demonstrasi traceback untuk debugging"""
    try:
        function_a()
    except Exception as e:
        print(f"Exception caught: {e}")
        print("\nFull traceback:")
        traceback.print_exc()
        
        print("\nFormatted traceback:")
        tb_lines = traceback.format_exc()
        print(tb_lines)

print("Demonstrating traceback:")
demonstrate_traceback()

# 10. LOGGING ERRORS
print("\n10. LOGGING ERRORS")
print("-" * 17)

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('error_demo.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

def divide_with_logging(a, b):
    """Division dengan error logging"""
    try:
        logger.info(f"Attempting division: {a} / {b}")
        result = a / b
        logger.info(f"Division successful: {result}")
        return result
    except ZeroDivisionError as e:
        logger.error(f"Division by zero error: {e}")
        return None
    except Exception as e:
        logger.exception(f"Unexpected error in division: {e}")
        return None

def process_file_with_logging(filename):
    """File processing dengan comprehensive logging"""
    try:
        logger.info(f"Starting to process file: {filename}")
        
        with open(filename, 'r') as file:
            content = file.read()
            word_count = len(content.split())
            
        logger.info(f"File processed successfully. Word count: {word_count}")
        return word_count
        
    except FileNotFoundError:
        logger.warning(f"File not found: {filename}")
        return 0
    except PermissionError:
        logger.error(f"Permission denied for file: {filename}")
        return -1
    except Exception as e:
        logger.exception(f"Unexpected error processing file {filename}")
        return -1

# Test logging
print("Testing error logging:")
print("(Check error_demo.log file for detailed logs)")

divide_with_logging(10, 2)
divide_with_logging(10, 0)

process_file_with_logging("test_file.txt")
process_file_with_logging("nonexistent.txt")

# 11. CONTEXT MANAGERS FOR ERROR HANDLING
print("\n11. CONTEXT MANAGERS FOR ERROR HANDLING")
print("-" * 39)

class DatabaseConnection:
    """Simulate database connection dengan proper error handling"""
    
    def __init__(self, db_name):
        self.db_name = db_name
        self.connected = False
    
    def __enter__(self):
        """Setup connection"""
        try:
            print(f"Connecting to database: {self.db_name}")
            # Simulate connection
            if self.db_name == "invalid_db":
                raise ConnectionError("Cannot connect to invalid database")
            self.connected = True
            print("Database connection established")
            return self
        except Exception as e:
            print(f"Failed to connect: {e}")
            raise
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Cleanup connection"""
        if self.connected:
            print("Closing database connection")
            self.connected = False
        
        if exc_type:
            print(f"Exception occurred: {exc_type.__name__}: {exc_val}")
            # Return False to propagate exception
            return False
        
        print("Database session completed successfully")
        return True
    
    def execute_query(self, query):
        """Execute database query"""
        if not self.connected:
            raise RuntimeError("Not connected to database")
        
        print(f"Executing query: {query}")
        
        # Simulate query execution
        if "DROP" in query.upper():
            raise RuntimeError("DROP operations not allowed")
        
        return f"Query executed: {query}"

# Test context manager
print("Testing context manager with error handling:")

# Successful connection
try:
    with DatabaseConnection("my_database") as db:
        result = db.execute_query("SELECT * FROM users")
        print(f"Result: {result}")
except Exception as e:
    print(f"Database operation failed: {e}")

print()

# Failed connection
try:
    with DatabaseConnection("invalid_db") as db:
        result = db.execute_query("SELECT * FROM users")
except Exception as e:
    print(f"Database operation failed: {e}")

print()

# Query error within successful connection
try:
    with DatabaseConnection("my_database") as db:
        result = db.execute_query("DROP TABLE users")
except Exception as e:
    print(f"Database operation failed: {e}")

# 12. BEST PRACTICES
print("\n12. BEST PRACTICES")
print("-" * 18)

def demonstrate_best_practices():
    """Demonstrasi best practices error handling"""
    
    print("✅ DO - Be specific with exceptions:")
    try:
        data = {"name": "Alice"}
        age = data["age"]  # KeyError
    except KeyError as e:
        print(f"Missing key: {e}")
    
    print("\n✅ DO - Use finally for cleanup:")
    file_handle = None
    try:
        file_handle = open("test_file.txt", "r")
        content = file_handle.read()
    except FileNotFoundError:
        print("File not found")
    finally:
        if file_handle and not file_handle.closed:
            file_handle.close()
            print("File closed in finally block")
    
    print("\n✅ DO - Log errors with context:")
    try:
        result = 10 / 0
    except ZeroDivisionError:
        logger.error("Division by zero in calculation module", extra={
            "operation": "division",
            "dividend": 10,
            "divisor": 0
        })
    
    print("\n❌ DON'T - Use bare except:")
    try:
        risky_operation = 10 / 0
    except Exception as e:  # Better than bare except
        print(f"Specific error handling: {e}")
    
    print("\n✅ DO - Validate input early:")
    def calculate_circle_area(radius):
        # Validate early
        if not isinstance(radius, (int, float)):
            raise TypeError("Radius must be a number")
        if radius < 0:
            raise ValueError("Radius must be non-negative")
        
        import math
        return math.pi * radius ** 2
    
    try:
        area = calculate_circle_area(5)
        print(f"Circle area: {area}")
        
        area = calculate_circle_area(-1)  # Will raise ValueError
    except (TypeError, ValueError) as e:
        print(f"Input validation failed: {e}")

demonstrate_best_practices()

# 13. PRACTICAL ERROR HANDLING PATTERNS
print("\n13. PRACTICAL ERROR HANDLING PATTERNS")
print("-" * 37)

def retry_with_backoff(func, max_retries=3, backoff_factor=1):
    """Retry function dengan exponential backoff"""
    import time
    
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            if attempt == max_retries - 1:
                # Last attempt, re-raise the exception
                raise e
            
            wait_time = backoff_factor * (2 ** attempt)
            print(f"Attempt {attempt + 1} failed: {e}")
            print(f"Retrying in {wait_time} seconds...")
            time.sleep(wait_time)

def unreliable_network_call():
    """Simulate unreliable network call"""
    import random
    
    if random.random() < 0.7:  # 70% chance of failure
        raise ConnectionError("Network error")
    
    return "Success: Data retrieved"

# Test retry pattern
print("Testing retry pattern:")
try:
    result = retry_with_backoff(unreliable_network_call, max_retries=3)
    print(f"Final result: {result}")
except Exception as e:
    print(f"All retries failed: {e}")

# Circuit breaker pattern (simplified)
class CircuitBreaker:
    """Simple circuit breaker untuk error handling"""
    
    def __init__(self, failure_threshold=3, timeout=10):
        self.failure_threshold = failure_threshold
        self.timeout = timeout
        self.failure_count = 0
        self.last_failure_time = None
        self.state = "CLOSED"  # CLOSED, OPEN, HALF_OPEN
    
    def call(self, func):
        """Call function melalui circuit breaker"""
        current_time = datetime.now()
        
        if self.state == "OPEN":
            # Check if timeout has passed
            if (current_time - self.last_failure_time).seconds >= self.timeout:
                self.state = "HALF_OPEN"
                print("Circuit breaker: Transitioning to HALF_OPEN")
            else:
                raise RuntimeError("Circuit breaker is OPEN")
        
        try:
            result = func()
            # Success - reset failure count
            if self.state == "HALF_OPEN":
                self.state = "CLOSED"
                print("Circuit breaker: Back to CLOSED state")
            self.failure_count = 0
            return result
            
        except Exception as e:
            self.failure_count += 1
            self.last_failure_time = current_time
            
            if self.failure_count >= self.failure_threshold:
                self.state = "OPEN"
                print(f"Circuit breaker: OPENED after {self.failure_count} failures")
            
            raise e

# Test circuit breaker
print("\nTesting circuit breaker pattern:")
circuit_breaker = CircuitBreaker(failure_threshold=2)

for i in range(5):
    try:
        result = circuit_breaker.call(unreliable_network_call)
        print(f"Call {i+1}: {result}")
    except Exception as e:
        print(f"Call {i+1} failed: {e}")

print("\n" + "="*50)
print("✅ Contoh error handling selesai!")
print("📋 File log 'error_demo.log' telah dibuat.")
print("Lanjutkan ke exercises.py untuk latihan.")
print("="*50)