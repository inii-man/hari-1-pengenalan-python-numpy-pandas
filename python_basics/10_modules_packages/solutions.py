"""
Modul 10: Solusi Modules dan Packages
=====================================

Solusi lengkap untuk latihan modules dan packages dalam Python.
"""

import sys
import os
import math
import datetime
import random
import json
import importlib
import importlib.util
import unittest
from pathlib import Path
from typing import Any, Optional, Tuple, List, Dict
import traceback

# SOLUSI LATIHAN 1: BASIC MODULE USAGE
print("=== SOLUSI LATIHAN 1: BASIC MODULE USAGE ===")

def latihan_1a():
    """
    Menggunakan math module untuk operasi matematika
    """
    import math
    
    print("Testing math module:")
    
    # Area lingkaran dengan radius 5
    radius = 5
    area = math.pi * radius ** 2
    print(f"Area lingkaran dengan radius {radius}: {area:.2f}")
    
    # Faktorial dari 6
    factorial_6 = math.factorial(6)
    print(f"Faktorial dari 6: {factorial_6}")
    
    # Akar kuadrat dari 144
    sqrt_144 = math.sqrt(144)
    print(f"Akar kuadrat dari 144: {sqrt_144}")
    
    # Bonus: beberapa fungsi math lainnya
    print(f"sin(π/2): {math.sin(math.pi/2)}")
    print(f"log(10): {math.log10(10)}")
    print(f"Ceiling 4.2: {math.ceil(4.2)}")

def latihan_1b():
    """
    Menggunakan datetime module untuk operasi tanggal dan waktu
    """
    from datetime import datetime, date, timedelta
    
    print("\nTesting datetime module:")
    
    # Tanggal dan waktu sekarang
    now = datetime.now()
    print(f"Sekarang: {now.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Tanggal hari ini saja
    today = date.today()
    print(f"Hari ini: {today}")
    
    # Tanggal 1 Januari 2024
    new_year_2024 = date(2024, 1, 1)
    print(f"1 Januari 2024: {new_year_2024}")
    
    # Selisih hari
    diff = today - new_year_2024
    print(f"Selisih hari dari 1 Jan 2024: {diff.days} hari")
    
    # Bonus: operasi datetime lainnya
    next_week = today + timedelta(days=7)
    print(f"Seminggu dari sekarang: {next_week}")

def latihan_1c():
    """
    Menggunakan random module untuk operasi random
    """
    import random
    
    print("\nTesting random module:")
    
    # 5 angka random antara 1-100
    random_numbers = [random.randint(1, 100) for _ in range(5)]
    print(f"5 angka random (1-100): {random_numbers}")
    
    # Random element dari list
    fruits = ['apple', 'banana', 'orange']
    random_fruit = random.choice(fruits)
    print(f"Random fruit: {random_fruit}")
    
    # Shuffle list
    numbers = [1, 2, 3, 4, 5]
    random.shuffle(numbers)
    print(f"Shuffled numbers: {numbers}")
    
    # Bonus: operasi random lainnya
    print(f"Random float (0-1): {random.random():.3f}")
    print(f"Random sample (2 items): {random.sample(fruits, 2)}")

# Test Latihan 1
latihan_1a()
latihan_1b()
latihan_1c()

# SOLUSI LATIHAN 2: MODULE EXPLORATION
print("\n=== SOLUSI LATIHAN 2: MODULE EXPLORATION ===")

def latihan_2a():
    """
    Eksplorasi sys module
    """
    import sys
    
    print("Eksplorasi sys module:")
    print(f"Python version: {sys.version}")
    print(f"Platform: {sys.platform}")
    print(f"Python executable: {sys.executable}")
    print(f"Command line arguments: {sys.argv}")
    print(f"Module search path (first 5):")
    for i, path in enumerate(sys.path[:5], 1):
        print(f"  {i}. {path}")

def latihan_2b():
    """
    Eksplorasi os module
    """
    import os
    
    print("\nEksplorasi os module:")
    print(f"Current working directory: {os.getcwd()}")
    
    # List files di current directory
    files = os.listdir('.')
    print(f"Files in current directory ({len(files)} items):")
    for file in files[:10]:  # Show first 10
        print(f"  - {file}")
    if len(files) > 10:
        print(f"  ... and {len(files) - 10} more")
    
    # Environment variable PATH
    path_env = os.environ.get('PATH', 'Not found')
    print(f"PATH environment variable length: {len(path_env)} characters")
    
    # Check file existence
    test_files = ['test.txt', 'README.md', 'nonexistent.txt']
    for file in test_files:
        exists = os.path.exists(file)
        if exists and os.path.isfile(file):
            size = os.path.getsize(file)
            print(f"File '{file}': exists, size: {size} bytes")
        else:
            print(f"File '{file}': does not exist")

def latihan_2c():
    """
    Module introspection
    """
    import json
    import inspect
    
    print("\nModule introspection - json module:")
    print(f"Module name: {json.__name__}")
    print(f"Module docstring: {json.__doc__[:100]}...")
    
    # All attributes
    all_attrs = dir(json)
    print(f"Total attributes: {len(all_attrs)}")
    
    # Public functions only
    public_funcs = [attr for attr in all_attrs 
                   if not attr.startswith('_') and callable(getattr(json, attr))]
    print(f"Public functions ({len(public_funcs)}): {public_funcs}")
    
    # Function signatures
    print("Function signatures:")
    for func_name in public_funcs[:3]:  # First 3 functions
        func = getattr(json, func_name)
        try:
            sig = inspect.signature(func)
            print(f"  {func_name}{sig}")
        except ValueError:
            print(f"  {func_name}: (signature not available)")

# Test Latihan 2
latihan_2a()
latihan_2b()
latihan_2c()

# SOLUSI LATIHAN 3: CREATING CUSTOM MODULES
print("\n=== SOLUSI LATIHAN 3: CREATING CUSTOM MODULES ===")

def latihan_3a():
    """
    Buat module math_operations.py
    """
    math_operations_content = '''"""
Math Operations Module
=====================

A simple module for mathematical operations.

Author: Python Student
Version: 1.0.0
"""

import math

# Constants
PI = 3.14159

def add(a, b):
    """Add two numbers"""
    return a + b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def power(base, exp):
    """Calculate base raised to the power of exp"""
    return base ** exp

def circle_area(radius):
    """Calculate area of circle using π * r²"""
    return PI * radius ** 2

def circle_area_precise(radius):
    """Calculate area of circle using math.pi for precision"""
    return math.pi * radius ** 2

# Additional useful functions
def factorial(n):
    """Calculate factorial of n"""
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def is_prime(n):
    """Check if number is prime"""
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def gcd(a, b):
    """Calculate Greatest Common Divisor"""
    while b:
        a, b = b, a % b
    return a

# Module info
def get_module_info():
    """Get module information"""
    return {
        "name": __name__,
        "version": "1.0.0",
        "functions": ["add", "multiply", "power", "circle_area", "factorial", "is_prime", "gcd"],
        "constants": ["PI"]
    }

if __name__ == "__main__":
    print("Testing math_operations module:")
    print(f"add(5, 3) = {add(5, 3)}")
    print(f"multiply(4, 6) = {multiply(4, 6)}")
    print(f"power(2, 3) = {power(2, 3)}")
    print(f"circle_area(5) = {circle_area(5):.2f}")
    print(f"factorial(5) = {factorial(5)}")
    print(f"is_prime(17) = {is_prime(17)}")
    print(f"gcd(48, 18) = {gcd(48, 18)}")
    print(f"Module info: {get_module_info()}")
'''
    
    with open("math_operations.py", "w") as f:
        f.write(math_operations_content)
    
    print("✅ Created math_operations.py")

def latihan_3b():
    """
    Buat module string_helpers.py
    """
    string_helpers_content = '''"""
String Helpers Module
====================

A module containing useful string manipulation functions.

Author: Python Student
Version: 1.0.0
"""

import re

def reverse_string(text):
    """Reverse a string"""
    return text[::-1]

def count_words(text):
    """Count words in text"""
    return len(text.split())

def is_palindrome(text):
    """Check if text is a palindrome (ignoring spaces and case)"""
    cleaned = re.sub(r'[^a-zA-Z0-9]', '', text.lower())
    return cleaned == cleaned[::-1]

def remove_vowels(text):
    """Remove vowels from text"""
    vowels = "aeiouAEIOU"
    return "".join(char for char in text if char not in vowels)

def capitalize_first_letter(text):
    """Capitalize first letter of each word"""
    return text.title()

# Additional string functions
def count_vowels(text):
    """Count vowels in text"""
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

def count_consonants(text):
    """Count consonants in text"""
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char.isalpha() and char not in vowels)

def acronym(text):
    """Create acronym from text"""
    words = text.split()
    return "".join(word[0].upper() for word in words if word)

def snake_case(text):
    """Convert text to snake_case"""
    return re.sub(r'[^a-zA-Z0-9]', '_', text.lower())

def camel_case(text):
    """Convert text to camelCase"""
    words = text.split()
    if not words:
        return ""
    return words[0].lower() + "".join(word.capitalize() for word in words[1:])

def char_frequency(text):
    """Get character frequency dictionary"""
    freq = {}
    for char in text.lower():
        if char.isalpha():
            freq[char] = freq.get(char, 0) + 1
    return freq

# Module info
def get_module_info():
    """Get module information"""
    return {
        "name": __name__,
        "version": "1.0.0",
        "functions": [
            "reverse_string", "count_words", "is_palindrome", 
            "remove_vowels", "capitalize_first_letter", "count_vowels",
            "count_consonants", "acronym", "snake_case", "camel_case", 
            "char_frequency"
        ]
    }

if __name__ == "__main__":
    print("Testing string_helpers module:")
    test_text = "Hello World Python"
    
    print(f"Original text: '{test_text}'")
    print(f"Reversed: '{reverse_string(test_text)}'")
    print(f"Word count: {count_words(test_text)}")
    print(f"Is palindrome: {is_palindrome(test_text)}")
    print(f"Without vowels: '{remove_vowels(test_text)}'")
    print(f"Capitalized: '{capitalize_first_letter(test_text)}'")
    print(f"Vowel count: {count_vowels(test_text)}")
    print(f"Acronym: '{acronym(test_text)}'")
    print(f"Snake case: '{snake_case(test_text)}'")
    print(f"Camel case: '{camel_case(test_text)}'")
    
    palindrome_test = "racecar"
    print(f"'{palindrome_test}' is palindrome: {is_palindrome(palindrome_test)}")
'''
    
    with open("string_helpers.py", "w") as f:
        f.write(string_helpers_content)
    
    print("✅ Created string_helpers.py")

def latihan_3c():
    """
    Test custom modules
    """
    # Add current directory to path for importing
    if '.' not in sys.path:
        sys.path.insert(0, '.')
    
    try:
        print("\nTesting math_operations module:")
        import math_operations
        
        print(f"Add: {math_operations.add(10, 5)}")
        print(f"Circle area: {math_operations.circle_area(3):.2f}")
        print(f"Is 17 prime: {math_operations.is_prime(17)}")
        
        # Test with from import
        from math_operations import power, factorial
        print(f"Power (2^8): {power(2, 8)}")
        print(f"Factorial (6): {factorial(6)}")
        
        # Test with alias
        import math_operations as math_ops
        print(f"GCD (48, 18): {math_ops.gcd(48, 18)}")
        
    except ImportError as e:
        print(f"Failed to import math_operations: {e}")
    
    try:
        print("\nTesting string_helpers module:")
        import string_helpers
        
        test_string = "Python Programming"
        print(f"Original: '{test_string}'")
        print(f"Reversed: '{string_helpers.reverse_string(test_string)}'")
        print(f"Acronym: '{string_helpers.acronym(test_string)}'")
        
        # Test specific imports
        from string_helpers import is_palindrome, count_vowels
        print(f"'level' is palindrome: {is_palindrome('level')}")
        print(f"Vowels in '{test_string}': {count_vowels(test_string)}")
        
        # Test with alias
        import string_helpers as str_help
        print(f"Camel case: '{str_help.camel_case(test_string)}'")
        
    except ImportError as e:
        print(f"Failed to import string_helpers: {e}")

# Execute Latihan 3
latihan_3a()
latihan_3b()
latihan_3c()

# SOLUSI LATIHAN 4: PACKAGE CREATION
print("\n=== SOLUSI LATIHAN 4: PACKAGE CREATION ===")

def latihan_4():
    """
    Buat package 'utilities' dengan struktur lengkap
    """
    # Create utilities directory
    utilities_dir = Path("utilities")
    utilities_dir.mkdir(exist_ok=True)
    
    # Create __init__.py
    init_content = '''"""
Utilities Package
================

A comprehensive package for various utility functions.

Modules:
- math_tools: Mathematical operations and Calculator class
- text_tools: Text processing and TextAnalyzer class  
- file_tools: File operations and FileHandler class

Author: Python Student
Version: 1.0.0
"""

# Import main classes for easy access
from .math_tools import Calculator
from .text_tools import TextAnalyzer
from .file_tools import FileHandler

# Package metadata
__version__ = "1.0.0"
__author__ = "Python Student"
__email__ = "student@python.com"

# Define what gets imported with "from utilities import *"
__all__ = [
    "Calculator",
    "TextAnalyzer", 
    "FileHandler",
    "get_package_info"
]

def get_package_info():
    """Get package information"""
    return {
        "name": "utilities",
        "version": __version__,
        "author": __author__,
        "modules": ["math_tools", "text_tools", "file_tools"],
        "classes": __all__[:-1]  # Exclude the function itself
    }

# Package-level constants
SUPPORTED_FILE_TYPES = ['.txt', '.json', '.csv', '.log']
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

# Package-level utility functions
def list_modules():
    """List all modules in the package"""
    return ["math_tools", "text_tools", "file_tools"]

def get_version():
    """Get package version"""
    return __version__
'''
    
    with open(utilities_dir / "__init__.py", "w") as f:
        f.write(init_content)
    
    # Create math_tools.py
    math_tools_content = '''"""
Math Tools Module
================

Mathematical operations and Calculator class.
"""

import math
from typing import List, Union

class Calculator:
    """A comprehensive calculator class with history tracking"""
    
    def __init__(self):
        self.history = []
        self.memory = 0
        self.last_result = 0
    
    def _record_operation(self, operation: str, result: float):
        """Record operation in history"""
        self.history.append({
            'operation': operation,
            'result': result
        })
        self.last_result = result
    
    def add(self, a: float, b: float) -> float:
        """Add two numbers"""
        result = a + b
        self._record_operation(f"{a} + {b}", result)
        return result
    
    def subtract(self, a: float, b: float) -> float:
        """Subtract two numbers"""
        result = a - b
        self._record_operation(f"{a} - {b}", result)
        return result
    
    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers"""
        result = a * b
        self._record_operation(f"{a} * {b}", result)
        return result
    
    def divide(self, a: float, b: float) -> float:
        """Divide two numbers"""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        result = a / b
        self._record_operation(f"{a} / {b}", result)
        return result
    
    def power(self, base: float, exponent: float) -> float:
        """Calculate power"""
        result = base ** exponent
        self._record_operation(f"{base} ^ {exponent}", result)
        return result
    
    def sqrt(self, number: float) -> float:
        """Calculate square root"""
        if number < 0:
            raise ValueError("Cannot calculate square root of negative number")
        result = math.sqrt(number)
        self._record_operation(f"√{number}", result)
        return result
    
    def percentage(self, value: float, percent: float) -> float:
        """Calculate percentage of value"""
        result = value * (percent / 100)
        self._record_operation(f"{percent}% of {value}", result)
        return result
    
    def factorial(self, n: int) -> int:
        """Calculate factorial"""
        if n < 0:
            raise ValueError("Factorial not defined for negative numbers")
        result = math.factorial(n)
        self._record_operation(f"{n}!", result)
        return result
    
    # Memory operations
    def memory_store(self, value: float):
        """Store value in memory"""
        self.memory = value
    
    def memory_recall(self) -> float:
        """Recall value from memory"""
        return self.memory
    
    def memory_clear(self):
        """Clear memory"""
        self.memory = 0
    
    def memory_add(self, value: float):
        """Add value to memory"""
        self.memory += value
    
    # History operations
    def get_history(self) -> List[dict]:
        """Get calculation history"""
        return self.history.copy()
    
    def clear_history(self):
        """Clear calculation history"""
        self.history.clear()
    
    def get_last_result(self) -> float:
        """Get last calculation result"""
        return self.last_result

# Standalone mathematical functions
def degrees_to_radians(degrees: float) -> float:
    """Convert degrees to radians"""
    return math.radians(degrees)

def radians_to_degrees(radians: float) -> float:
    """Convert radians to degrees"""
    return math.degrees(radians)

def distance_2d(x1: float, y1: float, x2: float, y2: float) -> float:
    """Calculate distance between two 2D points"""
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def area_circle(radius: float) -> float:
    """Calculate area of circle"""
    return math.pi * radius ** 2

def area_rectangle(width: float, height: float) -> float:
    """Calculate area of rectangle"""
    return width * height

def area_triangle(base: float, height: float) -> float:
    """Calculate area of triangle"""
    return 0.5 * base * height

def compound_interest(principal: float, rate: float, time: float, n: int = 1) -> float:
    """
    Calculate compound interest
    
    Args:
        principal: Initial amount
        rate: Annual interest rate (as decimal, e.g., 0.05 for 5%)
        time: Time in years
        n: Number of times interest is compounded per year
    """
    return principal * (1 + rate/n) ** (n * time)

# Statistical functions
def mean(numbers: List[Union[int, float]]) -> float:
    """Calculate arithmetic mean"""
    if not numbers:
        raise ValueError("Cannot calculate mean of empty list")
    return sum(numbers) / len(numbers)

def median(numbers: List[Union[int, float]]) -> float:
    """Calculate median"""
    if not numbers:
        raise ValueError("Cannot calculate median of empty list")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    if n % 2 == 0:
        return (sorted_nums[n//2 - 1] + sorted_nums[n//2]) / 2
    else:
        return sorted_nums[n//2]

def mode(numbers: List[Union[int, float]]) -> Union[int, float]:
    """Calculate mode (most frequent value)"""
    if not numbers:
        raise ValueError("Cannot calculate mode of empty list")
    
    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1
    
    max_freq = max(frequency.values())
    modes = [num for num, freq in frequency.items() if freq == max_freq]
    
    if len(modes) == len(numbers):  # All numbers appear once
        raise ValueError("No mode found - all values appear with equal frequency")
    
    return modes[0]  # Return first mode if multiple modes exist
'''
    
    with open(utilities_dir / "math_tools.py", "w") as f:
        f.write(math_tools_content)
    
    # Create text_tools.py
    text_tools_content = '''"""
Text Tools Module
================

Text processing and TextAnalyzer class.
"""

import re
import string
from typing import Dict, List, Tuple
from collections import Counter

class TextAnalyzer:
    """A comprehensive text analysis class"""
    
    def __init__(self):
        self.processed_texts = []
        self.analysis_cache = {}
    
    def analyze_text(self, text: str) -> Dict[str, any]:
        """Comprehensive text analysis"""
        if text in self.analysis_cache:
            return self.analysis_cache[text]
        
        analysis = {
            'original_text': text,
            'length': len(text),
            'word_count': self.count_words(text),
            'sentence_count': self.count_sentences(text),
            'paragraph_count': self.count_paragraphs(text),
            'character_count': self.count_characters(text),
            'vowel_count': self.count_vowels(text),
            'consonant_count': self.count_consonants(text),
            'digit_count': self.count_digits(text),
            'uppercase_count': self.count_uppercase(text),
            'lowercase_count': self.count_lowercase(text),
            'space_count': text.count(' '),
            'most_common_words': self.get_most_common_words(text, 5),
            'readability_score': self.calculate_readability(text),
            'avg_word_length': self.average_word_length(text),
            'longest_word': self.get_longest_word(text),
            'shortest_word': self.get_shortest_word(text)
        }
        
        self.analysis_cache[text] = analysis
        self.processed_texts.append(text)
        return analysis
    
    def count_words(self, text: str) -> int:
        """Count words in text"""
        return len(text.split())
    
    def count_sentences(self, text: str) -> int:
        """Count sentences in text"""
        sentence_endings = r'[.!?]+\s+'
        sentences = re.split(sentence_endings, text.strip())
        return len([s for s in sentences if s.strip()])
    
    def count_paragraphs(self, text: str) -> int:
        """Count paragraphs in text"""
        paragraphs = text.split('\n\n')
        return len([p for p in paragraphs if p.strip()])
    
    def count_characters(self, text: str, include_spaces: bool = True) -> int:
        """Count characters in text"""
        if include_spaces:
            return len(text)
        else:
            return len(text.replace(' ', ''))
    
    def count_vowels(self, text: str) -> int:
        """Count vowels in text"""
        vowels = "aeiouAEIOU"
        return sum(1 for char in text if char in vowels)
    
    def count_consonants(self, text: str) -> int:
        """Count consonants in text"""
        vowels = "aeiouAEIOU"
        return sum(1 for char in text if char.isalpha() and char not in vowels)
    
    def count_digits(self, text: str) -> int:
        """Count digits in text"""
        return sum(1 for char in text if char.isdigit())
    
    def count_uppercase(self, text: str) -> int:
        """Count uppercase letters"""
        return sum(1 for char in text if char.isupper())
    
    def count_lowercase(self, text: str) -> int:
        """Count lowercase letters"""
        return sum(1 for char in text if char.islower())
    
    def get_most_common_words(self, text: str, n: int = 10) -> List[Tuple[str, int]]:
        """Get most common words"""
        words = re.findall(r'\b\w+\b', text.lower())
        # Remove common stop words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should'}
        filtered_words = [word for word in words if word not in stop_words]
        return Counter(filtered_words).most_common(n)
    
    def calculate_readability(self, text: str) -> float:
        """Calculate simple readability score (based on avg sentence length)"""
        word_count = self.count_words(text)
        sentence_count = self.count_sentences(text)
        
        if sentence_count == 0:
            return 0
        
        avg_sentence_length = word_count / sentence_count
        
        # Simple readability scale (lower is easier)
        if avg_sentence_length <= 10:
            return 1.0  # Very easy
        elif avg_sentence_length <= 15:
            return 2.0  # Easy
        elif avg_sentence_length <= 20:
            return 3.0  # Medium
        elif avg_sentence_length <= 25:
            return 4.0  # Hard
        else:
            return 5.0  # Very hard
    
    def average_word_length(self, text: str) -> float:
        """Calculate average word length"""
        words = text.split()
        if not words:
            return 0
        total_length = sum(len(word.strip(string.punctuation)) for word in words)
        return total_length / len(words)
    
    def get_longest_word(self, text: str) -> str:
        """Get longest word in text"""
        words = re.findall(r'\b\w+\b', text)
        return max(words, key=len) if words else ""
    
    def get_shortest_word(self, text: str) -> str:
        """Get shortest word in text"""
        words = re.findall(r'\b\w+\b', text)
        return min(words, key=len) if words else ""
    
    def find_patterns(self, text: str, pattern: str) -> List[str]:
        """Find all matches of a regex pattern"""
        return re.findall(pattern, text)
    
    def extract_emails(self, text: str) -> List[str]:
        """Extract email addresses from text"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        return re.findall(email_pattern, text)
    
    def extract_urls(self, text: str) -> List[str]:
        """Extract URLs from text"""
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        return re.findall(url_pattern, text)
    
    def extract_phone_numbers(self, text: str) -> List[str]:
        """Extract phone numbers from text"""
        phone_pattern = r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b'
        return re.findall(phone_pattern, text)
    
    def get_processed_count(self) -> int:
        """Get number of processed texts"""
        return len(self.processed_texts)
    
    def clear_cache(self):
        """Clear analysis cache"""
        self.analysis_cache.clear()

# Standalone text processing functions
def clean_text(text: str) -> str:
    """Clean and normalize text"""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text.strip())
    # Remove special characters (keep basic punctuation)
    text = re.sub(r'[^\w\s.,!?;:-]', '', text)
    return text

def normalize_case(text: str, case_type: str = 'lower') -> str:
    """Normalize text case"""
    case_type = case_type.lower()
    if case_type == 'lower':
        return text.lower()
    elif case_type == 'upper':
        return text.upper()
    elif case_type == 'title':
        return text.title()
    elif case_type == 'sentence':
        return text.capitalize()
    else:
        return text

def remove_punctuation(text: str) -> str:
    """Remove punctuation from text"""
    return text.translate(str.maketrans('', '', string.punctuation))

def extract_words(text: str) -> List[str]:
    """Extract words from text"""
    return re.findall(r'\b\w+\b', text.lower())

def create_word_frequency(text: str) -> Dict[str, int]:
    """Create word frequency dictionary"""
    words = extract_words(text)
    return dict(Counter(words))

def text_similarity(text1: str, text2: str) -> float:
    """Calculate basic text similarity using word overlap"""
    words1 = set(extract_words(text1))
    words2 = set(extract_words(text2))
    
    if not words1 and not words2:
        return 1.0
    if not words1 or not words2:
        return 0.0
    
    intersection = words1.intersection(words2)
    union = words1.union(words2)
    
    return len(intersection) / len(union)

def generate_acronym(text: str) -> str:
    """Generate acronym from text"""
    words = text.split()
    return "".join(word[0].upper() for word in words if word and word[0].isalpha())

def word_wrap(text: str, width: int = 80) -> str:
    """Wrap text to specified width"""
    words = text.split()
    lines = []
    current_line = []
    current_length = 0
    
    for word in words:
        if current_length + len(word) + len(current_line) <= width:
            current_line.append(word)
            current_length += len(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
            current_line = [word]
            current_length = len(word)
    
    if current_line:
        lines.append(' '.join(current_line))
    
    return '\n'.join(lines)
'''
    
    with open(utilities_dir / "text_tools.py", "w") as f:
        f.write(text_tools_content)
    
    # Create file_tools.py
    file_tools_content = '''"""
File Tools Module
================

File operations and FileHandler class.
"""

import os
import json
import csv
import shutil
from pathlib import Path
from typing import Any, Dict, List, Optional, Union
import tempfile
import zipfile
import hashlib

class FileHandler:
    """A comprehensive file handling class"""
    
    def __init__(self, base_path: str = "."):
        self.base_path = Path(base_path)
        self.operation_log = []
    
    def _log_operation(self, operation: str, file_path: str, success: bool, message: str = ""):
        """Log file operation"""
        self.operation_log.append({
            'operation': operation,
            'file_path': file_path,
            'success': success,
            'message': message
        })
    
    def read_text_file(self, file_path: str, encoding: str = 'utf-8') -> Optional[str]:
        """Read text file content"""
        try:
            full_path = self.base_path / file_path
            with open(full_path, 'r', encoding=encoding) as f:
                content = f.read()
            self._log_operation('read_text', str(full_path), True)
            return content
        except Exception as e:
            self._log_operation('read_text', str(full_path), False, str(e))
            return None
    
    def write_text_file(self, file_path: str, content: str, encoding: str = 'utf-8') -> bool:
        """Write content to text file"""
        try:
            full_path = self.base_path / file_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            with open(full_path, 'w', encoding=encoding) as f:
                f.write(content)
            self._log_operation('write_text', str(full_path), True)
            return True
        except Exception as e:
            self._log_operation('write_text', str(full_path), False, str(e))
            return False
    
    def append_text_file(self, file_path: str, content: str, encoding: str = 'utf-8') -> bool:
        """Append content to text file"""
        try:
            full_path = self.base_path / file_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            with open(full_path, 'a', encoding=encoding) as f:
                f.write(content)
            self._log_operation('append_text', str(full_path), True)
            return True
        except Exception as e:
            self._log_operation('append_text', str(full_path), False, str(e))
            return False
    
    def read_json_file(self, file_path: str) -> Optional[Dict[str, Any]]:
        """Read JSON file"""
        try:
            full_path = self.base_path / file_path
            with open(full_path, 'r') as f:
                data = json.load(f)
            self._log_operation('read_json', str(full_path), True)
            return data
        except Exception as e:
            self._log_operation('read_json', str(full_path), False, str(e))
            return None
    
    def write_json_file(self, file_path: str, data: Any, indent: int = 2) -> bool:
        """Write data to JSON file"""
        try:
            full_path = self.base_path / file_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            with open(full_path, 'w') as f:
                json.dump(data, f, indent=indent, ensure_ascii=False)
            self._log_operation('write_json', str(full_path), True)
            return True
        except Exception as e:
            self._log_operation('write_json', str(full_path), False, str(e))
            return False
    
    def read_csv_file(self, file_path: str, delimiter: str = ',') -> Optional[List[Dict[str, str]]]:
        """Read CSV file as list of dictionaries"""
        try:
            full_path = self.base_path / file_path
            with open(full_path, 'r', newline='') as f:
                reader = csv.DictReader(f, delimiter=delimiter)
                data = list(reader)
            self._log_operation('read_csv', str(full_path), True)
            return data
        except Exception as e:
            self._log_operation('read_csv', str(full_path), False, str(e))
            return None
    
    def write_csv_file(self, file_path: str, data: List[Dict[str, Any]], delimiter: str = ',') -> bool:
        """Write data to CSV file"""
        try:
            if not data:
                return False
            
            full_path = self.base_path / file_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(full_path, 'w', newline='') as f:
                fieldnames = data[0].keys()
                writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=delimiter)
                writer.writeheader()
                writer.writerows(data)
            
            self._log_operation('write_csv', str(full_path), True)
            return True
        except Exception as e:
            self._log_operation('write_csv', str(full_path), False, str(e))
            return False
    
    def copy_file(self, source: str, destination: str) -> bool:
        """Copy file from source to destination"""
        try:
            src_path = self.base_path / source
            dst_path = self.base_path / destination
            dst_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_path, dst_path)
            self._log_operation('copy', f"{src_path} -> {dst_path}", True)
            return True
        except Exception as e:
            self._log_operation('copy', f"{source} -> {destination}", False, str(e))
            return False
    
    def move_file(self, source: str, destination: str) -> bool:
        """Move file from source to destination"""
        try:
            src_path = self.base_path / source
            dst_path = self.base_path / destination
            dst_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(src_path, dst_path)
            self._log_operation('move', f"{src_path} -> {dst_path}", True)
            return True
        except Exception as e:
            self._log_operation('move', f"{source} -> {destination}", False, str(e))
            return False
    
    def delete_file(self, file_path: str) -> bool:
        """Delete file"""
        try:
            full_path = self.base_path / file_path
            full_path.unlink()
            self._log_operation('delete', str(full_path), True)
            return True
        except Exception as e:
            self._log_operation('delete', str(full_path), False, str(e))
            return False
    
    def file_exists(self, file_path: str) -> bool:
        """Check if file exists"""
        full_path = self.base_path / file_path
        return full_path.exists() and full_path.is_file()
    
    def get_file_size(self, file_path: str) -> Optional[int]:
        """Get file size in bytes"""
        try:
            full_path = self.base_path / file_path
            return full_path.stat().st_size
        except Exception:
            return None
    
    def get_file_info(self, file_path: str) -> Optional[Dict[str, Any]]:
        """Get comprehensive file information"""
        try:
            full_path = self.base_path / file_path
            stat = full_path.stat()
            
            return {
                'name': full_path.name,
                'path': str(full_path),
                'size': stat.st_size,
                'created': stat.st_ctime,
                'modified': stat.st_mtime,
                'accessed': stat.st_atime,
                'is_file': full_path.is_file(),
                'is_directory': full_path.is_dir(),
                'suffix': full_path.suffix,
                'parent': str(full_path.parent)
            }
        except Exception as e:
            return None
    
    def list_files(self, directory: str = "", pattern: str = "*") -> List[str]:
        """List files in directory matching pattern"""
        try:
            dir_path = self.base_path / directory
            files = [str(f.relative_to(self.base_path)) for f in dir_path.glob(pattern) if f.is_file()]
            return sorted(files)
        except Exception:
            return []
    
    def create_directory(self, dir_path: str) -> bool:
        """Create directory"""
        try:
            full_path = self.base_path / dir_path
            full_path.mkdir(parents=True, exist_ok=True)
            self._log_operation('create_dir', str(full_path), True)
            return True
        except Exception as e:
            self._log_operation('create_dir', str(full_path), False, str(e))
            return False
    
    def calculate_file_hash(self, file_path: str, algorithm: str = 'md5') -> Optional[str]:
        """Calculate file hash"""
        try:
            full_path = self.base_path / file_path
            hash_algo = hashlib.new(algorithm)
            
            with open(full_path, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hash_algo.update(chunk)
            
            return hash_algo.hexdigest()
        except Exception:
            return None
    
    def backup_file(self, file_path: str, backup_suffix: str = '.bak') -> bool:
        """Create backup of file"""
        backup_path = file_path + backup_suffix
        return self.copy_file(file_path, backup_path)
    
    def get_operation_log(self) -> List[Dict[str, Any]]:
        """Get operation log"""
        return self.operation_log.copy()
    
    def clear_operation_log(self):
        """Clear operation log"""
        self.operation_log.clear()

# Standalone file utility functions
def get_file_extension(file_path: str) -> str:
    """Get file extension"""
    return Path(file_path).suffix

def change_file_extension(file_path: str, new_extension: str) -> str:
    """Change file extension"""
    path = Path(file_path)
    return str(path.with_suffix(new_extension))

def get_filename_without_extension(file_path: str) -> str:
    """Get filename without extension"""
    return Path(file_path).stem

def join_paths(*paths) -> str:
    """Join multiple paths"""
    return str(Path(*paths))

def normalize_path(file_path: str) -> str:
    """Normalize file path"""
    return str(Path(file_path).resolve())

def is_binary_file(file_path: str) -> bool:
    """Check if file is binary"""
    try:
        with open(file_path, 'rb') as f:
            chunk = f.read(1024)
            return b'\x00' in chunk
    except Exception:
        return False

def compress_files(file_paths: List[str], zip_path: str) -> bool:
    """Compress files to ZIP archive"""
    try:
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
            for file_path in file_paths:
                if Path(file_path).exists():
                    zf.write(file_path, Path(file_path).name)
        return True
    except Exception:
        return False

def extract_zip(zip_path: str, extract_to: str = ".") -> bool:
    """Extract ZIP archive"""
    try:
        with zipfile.ZipFile(zip_path, 'r') as zf:
            zf.extractall(extract_to)
        return True
    except Exception:
        return False

def find_files_by_pattern(directory: str, pattern: str) -> List[str]:
    """Find files matching pattern recursively"""
    try:
        dir_path = Path(directory)
        return [str(f) for f in dir_path.rglob(pattern) if f.is_file()]
    except Exception:
        return []

def get_directory_size(directory: str) -> int:
    """Get total size of directory"""
    try:
        total_size = 0
        for path in Path(directory).rglob('*'):
            if path.is_file():
                total_size += path.stat().st_size
        return total_size
    except Exception:
        return 0

def clean_empty_directories(directory: str) -> int:
    """Remove empty directories recursively"""
    removed_count = 0
    try:
        for path in sorted(Path(directory).rglob('*'), reverse=True):
            if path.is_dir() and not any(path.iterdir()):
                path.rmdir()
                removed_count += 1
    except Exception:
        pass
    return removed_count
'''
    
    with open(utilities_dir / "file_tools.py", "w") as f:
        f.write(file_tools_content)
    
    print("✅ Created utilities package with complete structure:")
    print("   - utilities/__init__.py (package setup)")
    print("   - utilities/math_tools.py (Calculator class)")
    print("   - utilities/text_tools.py (TextAnalyzer class)")
    print("   - utilities/file_tools.py (FileHandler class)")

# Execute Latihan 4
latihan_4()

# Test the utilities package
try:
    print("\nTesting utilities package:")
    
    # Add current directory to path
    if '.' not in sys.path:
        sys.path.insert(0, '.')
    
    import utilities
    
    print(f"Package info: {utilities.get_package_info()}")
    
    # Test Calculator
    calc = utilities.Calculator()
    result = calc.add(10, 5)
    print(f"Calculator test: 10 + 5 = {result}")
    
    # Test TextAnalyzer
    analyzer = utilities.TextAnalyzer()
    analysis = analyzer.analyze_text("Hello Python World!")
    print(f"Text analysis: {analysis['word_count']} words, {analysis['vowel_count']} vowels")
    
    # Test FileHandler
    handler = utilities.FileHandler()
    test_data = {"test": "data", "numbers": [1, 2, 3]}
    if handler.write_json_file("test_output.json", test_data):
        print("FileHandler test: JSON file created successfully")
    
except ImportError as e:
    print(f"Could not test utilities package: {e}")

print("\n" + "="*50)
print("✅ Module 10 - Modules dan Packages SELESAI!")
print("📦 Total files created:")
print("   - math_operations.py")
print("   - string_helpers.py")
print("   - utilities/ package (4 files)")
print("   - Various test/demo files")
print()
print("🎯 Semua 10 modules Python basics telah selesai!")
print("🚀 Selamat! Anda telah menguasai fundamental Python.")
print("="*50)