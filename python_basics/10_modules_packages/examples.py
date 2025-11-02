"""
Modul 10: Contoh Modules dan Packages
=====================================

File ini berisi contoh-contoh lengkap penggunaan modules dan packages dalam Python.
"""

print("=== MODUL 10: MODULES DAN PACKAGES ===\n")

import sys
import os
import json
import math
import random
import datetime
from pathlib import Path
import importlib
import inspect

# 1. BASIC MODULE IMPORTS
print("1. BASIC MODULE IMPORTS")
print("-" * 23)

# Standard import
print("Standard import:")
import math
print(f"math.pi = {math.pi}")
print(f"math.sqrt(16) = {math.sqrt(16)}")

# From import
print("\nFrom import:")
from datetime import datetime, date
now = datetime.now()
print(f"Current time: {now}")
print(f"Today's date: {date.today()}")

# Import with alias
print("\nImport dengan alias:")
import random as rnd
import os as operating_system

print(f"Random number: {rnd.randint(1, 100)}")
print(f"Current directory: {operating_system.getcwd()}")

# Multiple imports
print("\nMultiple imports:")
from math import pi, sqrt, cos, sin, tan
print(f"π = {pi:.4f}")
print(f"√25 = {sqrt(25)}")
print(f"cos(0) = {cos(0)}")

# 2. EXPLORING BUILT-IN MODULES
print("\n2. EXPLORING BUILT-IN MODULES")
print("-" * 30)

# Os module
print("OS Module:")
print(f"Current working directory: {os.getcwd()}")
print(f"Python path: {os.environ.get('PYTHONPATH', 'Not set')}")
print(f"Files in current directory: {os.listdir('.')[:5]}...")  # First 5 files

# Sys module
print("\nSys Module:")
print(f"Python version: {sys.version}")
print(f"Platform: {sys.platform}")
print(f"Python executable: {sys.executable}")
print(f"Module search path (first 3): {sys.path[:3]}")

# JSON module
print("\nJSON Module:")
data = {
    "name": "Python Course",
    "modules": 10,
    "topics": ["variables", "functions", "modules"],
    "active": True
}
json_string = json.dumps(data, indent=2)
print(f"Python to JSON:\n{json_string}")

parsed_data = json.loads(json_string)
print(f"JSON back to Python: {parsed_data['name']}")

# Pathlib module
print("\nPathlib Module:")
current_path = Path.cwd()
print(f"Current path: {current_path}")
print(f"Parent directory: {current_path.parent}")
print(f"Home directory: {Path.home()}")

# Create example file for demonstration
example_file = current_path / "example.txt"
with open(example_file, "w") as f:
    f.write("This is an example file for module demo.")

print(f"File exists: {example_file.exists()}")
print(f"File size: {example_file.stat().st_size} bytes")

# 3. MODULE ATTRIBUTES AND INTROSPECTION
print("\n3. MODULE ATTRIBUTES AND INTROSPECTION")
print("-" * 39)

print("Math module attributes:")
print(f"Module name: {math.__name__}")
print(f"Module file: {math.__file__}")
print(f"Module doc: {math.__doc__[:50]}...")

# Get all attributes
math_attributes = [attr for attr in dir(math) if not attr.startswith('_')]
print(f"Public attributes in math module: {len(math_attributes)}")
print(f"First 10 attributes: {math_attributes[:10]}")

# Inspect module
print("\nModule inspection:")
print(f"Math module functions:")
for name in math_attributes[:5]:
    obj = getattr(math, name)
    if callable(obj):
        print(f"  {name}: {inspect.signature(obj) if hasattr(inspect, 'signature') else 'function'}")
    else:
        print(f"  {name}: {obj} (constant)")

# 4. CREATING CUSTOM MODULES
print("\n4. CREATING CUSTOM MODULES")
print("-" * 26)

# Create simple module file
simple_module_content = '''"""
Simple calculator module
"""

VERSION = "1.0.0"
AUTHOR = "Python Student"

def add(a, b):
    """Add two numbers"""
    return a + b

def subtract(a, b):
    """Subtract two numbers"""
    return a - b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

def divide(a, b):
    """Divide two numbers"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def get_info():
    """Get module information"""
    return f"Calculator Module v{VERSION} by {AUTHOR}"

# This runs only when module is executed directly
if __name__ == "__main__":
    print("Testing calculator module:")
    print(f"5 + 3 = {add(5, 3)}")
    print(f"10 - 4 = {subtract(10, 4)}")
    print(f"6 * 7 = {multiply(6, 7)}")
    print(f"15 / 3 = {divide(15, 3)}")
    print(get_info())
'''

# Write module to file
with open("simple_calculator.py", "w") as f:
    f.write(simple_module_content)

print("Created simple_calculator.py module")

# Import and use the custom module
sys.path.insert(0, '.')  # Add current directory to path

try:
    import simple_calculator
    
    print("\nUsing custom module:")
    print(f"Addition: {simple_calculator.add(10, 5)}")
    print(f"Division: {simple_calculator.divide(20, 4)}")
    print(f"Module info: {simple_calculator.get_info()}")
    print(f"Module version: {simple_calculator.VERSION}")
    
except ImportError as e:
    print(f"Could not import custom module: {e}")

# 5. DYNAMIC IMPORTS
print("\n5. DYNAMIC IMPORTS")
print("-" * 18)

def import_module_dynamically(module_name):
    """Import module dynamically by name"""
    try:
        module = importlib.import_module(module_name)
        return module
    except ImportError as e:
        print(f"Failed to import {module_name}: {e}")
        return None

# Test dynamic imports
modules_to_test = ["math", "json", "datetime", "nonexistent_module"]

print("Testing dynamic imports:")
for module_name in modules_to_test:
    module = import_module_dynamically(module_name)
    if module:
        print(f"✅ Successfully imported {module_name}")
        if hasattr(module, '__version__'):
            print(f"   Version: {module.__version__}")
    else:
        print(f"❌ Failed to import {module_name}")

# Conditional imports
print("\nConditional imports:")
try:
    import numpy as np
    print("✅ NumPy is available")
    numpy_available = True
except ImportError:
    print("❌ NumPy is not available")
    numpy_available = False

try:
    import pandas as pd
    print("✅ Pandas is available")
    pandas_available = True
except ImportError:
    print("❌ Pandas is not available")
    pandas_available = False

# 6. PACKAGE CREATION
print("\n6. PACKAGE CREATION")
print("-" * 19)

# Create a sample package structure
def create_sample_package():
    """Create a sample package structure"""
    
    # Create main package directory
    package_dir = Path("sample_package")
    package_dir.mkdir(exist_ok=True)
    
    # Create __init__.py for main package
    init_content = '''"""
Sample Package for demonstration
================================

This package contains utilities for:
- Math operations
- String processing  
- Data handling
"""

__version__ = "1.0.0"
__author__ = "Python Student"

# Import main modules
from .math_utils import Calculator
from .string_utils import TextProcessor
from .data_utils import DataHandler

# Package-level convenience functions
def get_package_info():
    return f"Sample Package v{__version__} by {__author__}"

# Define what gets imported with "from sample_package import *"
__all__ = ["Calculator", "TextProcessor", "DataHandler", "get_package_info"]
'''
    
    with open(package_dir / "__init__.py", "w") as f:
        f.write(init_content)
    
    # Create math_utils module
    math_utils_content = '''"""
Math utilities module
"""

class Calculator:
    """A simple calculator class"""
    
    def __init__(self):
        self.history = []
    
    def add(self, a, b):
        """Add two numbers"""
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a, b):
        """Subtract two numbers"""
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a, b):
        """Multiply two numbers"""
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result
    
    def divide(self, a, b):
        """Divide two numbers"""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result
    
    def get_history(self):
        """Get calculation history"""
        return self.history.copy()
    
    def clear_history(self):
        """Clear calculation history"""
        self.history.clear()

def factorial(n):
    """Calculate factorial of n"""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

def gcd(a, b):
    """Calculate greatest common divisor"""
    while b:
        a, b = b, a % b
    return a
'''
    
    with open(package_dir / "math_utils.py", "w") as f:
        f.write(math_utils_content)
    
    # Create string_utils module
    string_utils_content = '''"""
String processing utilities module
"""

class TextProcessor:
    """A text processing utility class"""
    
    def __init__(self):
        self.processed_texts = []
    
    def clean_text(self, text):
        """Clean and normalize text"""
        cleaned = text.strip().lower()
        self.processed_texts.append(cleaned)
        return cleaned
    
    def word_count(self, text):
        """Count words in text"""
        return len(text.split())
    
    def reverse_words(self, text):
        """Reverse word order in text"""
        words = text.split()
        return " ".join(reversed(words))
    
    def capitalize_words(self, text):
        """Capitalize each word"""
        return text.title()
    
    def get_processed_count(self):
        """Get number of processed texts"""
        return len(self.processed_texts)

def is_palindrome(text):
    """Check if text is a palindrome"""
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]

def count_vowels(text):
    """Count vowels in text"""
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

def acronym(text):
    """Create acronym from text"""
    words = text.split()
    return "".join(word[0].upper() for word in words if word)
'''
    
    with open(package_dir / "string_utils.py", "w") as f:
        f.write(string_utils_content)
    
    # Create data_utils module
    data_utils_content = '''"""
Data handling utilities module
"""

import json
from pathlib import Path

class DataHandler:
    """A data handling utility class"""
    
    def __init__(self):
        self.data_cache = {}
    
    def save_json(self, data, filename):
        """Save data to JSON file"""
        try:
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving JSON: {e}")
            return False
    
    def load_json(self, filename):
        """Load data from JSON file"""
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
            self.data_cache[filename] = data
            return data
        except Exception as e:
            print(f"Error loading JSON: {e}")
            return None
    
    def save_text(self, text, filename):
        """Save text to file"""
        try:
            with open(filename, 'w') as f:
                f.write(text)
            return True
        except Exception as e:
            print(f"Error saving text: {e}")
            return False
    
    def load_text(self, filename):
        """Load text from file"""
        try:
            with open(filename, 'r') as f:
                text = f.read()
            return text
        except Exception as e:
            print(f"Error loading text: {e}")
            return None
    
    def get_cache_info(self):
        """Get information about cached data"""
        return {
            "cached_files": list(self.data_cache.keys()),
            "cache_size": len(self.data_cache)
        }

def merge_dicts(*dicts):
    """Merge multiple dictionaries"""
    result = {}
    for d in dicts:
        result.update(d)
    return result

def filter_dict(data, keys):
    """Filter dictionary by specified keys"""
    return {k: v for k, v in data.items() if k in keys}

def deep_get(data, path, default=None):
    """Get nested dictionary value using dot notation path"""
    keys = path.split('.')
    current = data
    
    try:
        for key in keys:
            current = current[key]
        return current
    except (KeyError, TypeError):
        return default
'''
    
    with open(package_dir / "data_utils.py", "w") as f:
        f.write(data_utils_content)
    
    print("✅ Created sample_package with:")
    print("   - __init__.py (package initialization)")
    print("   - math_utils.py (Calculator class & functions)")
    print("   - string_utils.py (TextProcessor class & functions)")
    print("   - data_utils.py (DataHandler class & functions)")

# Create the sample package
create_sample_package()

# 7. USING CUSTOM PACKAGE
print("\n7. USING CUSTOM PACKAGE")
print("-" * 23)

# Add package directory to Python path
package_path = str(Path.cwd())
if package_path not in sys.path:
    sys.path.insert(0, package_path)

try:
    # Import entire package
    import sample_package
    
    print(f"Package info: {sample_package.get_package_info()}")
    print(f"Package version: {sample_package.__version__}")
    
    # Use Calculator from package
    print("\nUsing Calculator:")
    calc = sample_package.Calculator()
    print(f"5 + 3 = {calc.add(5, 3)}")
    print(f"10 * 2 = {calc.multiply(10, 2)}")
    print(f"History: {calc.get_history()}")
    
    # Use TextProcessor from package
    print("\nUsing TextProcessor:")
    processor = sample_package.TextProcessor()
    text = "Hello World Python"
    print(f"Original: {text}")
    print(f"Reversed words: {processor.reverse_words(text)}")
    print(f"Word count: {processor.word_count(text)}")
    
    # Use DataHandler from package
    print("\nUsing DataHandler:")
    handler = sample_package.DataHandler()
    test_data = {"name": "Python", "version": 3.9, "features": ["modules", "packages"]}
    
    if handler.save_json(test_data, "test_data.json"):
        print("✅ Data saved to JSON")
    
    loaded_data = handler.load_json("test_data.json")
    if loaded_data:
        print(f"✅ Data loaded: {loaded_data}")
    
except ImportError as e:
    print(f"Failed to import package: {e}")

# 8. ADVANCED IMPORT TECHNIQUES
print("\n8. ADVANCED IMPORT TECHNIQUES")
print("-" * 29)

# Relative imports (would work within package structure)
print("Relative imports example (for reference):")
print("# Within a package:")
print("# from .math_utils import Calculator")
print("# from ..parent_package import some_module")
print("# from . import sibling_module")

# Import specific items
print("\nSpecific imports from custom package:")
try:
    from sample_package.math_utils import factorial, gcd
    from sample_package.string_utils import is_palindrome, count_vowels
    from sample_package.data_utils import merge_dicts
    
    print(f"factorial(5) = {factorial(5)}")
    print(f"gcd(48, 18) = {gcd(48, 18)}")
    print(f"is_palindrome('racecar') = {is_palindrome('racecar')}")
    print(f"count_vowels('hello world') = {count_vowels('hello world')}")
    
    dict1 = {"a": 1, "b": 2}
    dict2 = {"c": 3, "d": 4}
    merged = merge_dicts(dict1, dict2)
    print(f"merge_dicts({dict1}, {dict2}) = {merged}")
    
except ImportError as e:
    print(f"Import failed: {e}")

# Import with error handling
print("\nSafe import with fallback:")
def safe_import(module_name, fallback_name=None):
    """Safely import module with optional fallback"""
    try:
        return importlib.import_module(module_name)
    except ImportError:
        if fallback_name:
            try:
                return importlib.import_module(fallback_name)
            except ImportError:
                return None
        return None

# Test safe imports
test_modules = [
    ("numpy", "math"),  # Try numpy, fallback to math
    ("pandas", None),   # Try pandas, no fallback
    ("math", None)      # Try math (should work)
]

for primary, fallback in test_modules:
    module = safe_import(primary, fallback)
    if module:
        print(f"✅ Imported {module.__name__}")
    else:
        print(f"❌ Could not import {primary}")

# 9. MODULE SEARCH PATH AND PYTHONPATH
print("\n9. MODULE SEARCH PATH AND PYTHONPATH")
print("-" * 36)

print("Current Python module search path:")
for i, path in enumerate(sys.path[:10], 1):  # Show first 10 paths
    print(f"  {i:2d}. {path}")

if len(sys.path) > 10:
    print(f"     ... and {len(sys.path) - 10} more paths")

# Show where modules are found
def find_module_location(module_name):
    """Find where a module is located"""
    try:
        spec = importlib.util.find_spec(module_name)
        if spec and spec.origin:
            return spec.origin
        else:
            return "Built-in or namespace module"
    except (ImportError, ValueError):
        return "Module not found"

print("\nModule locations:")
sample_modules = ["sys", "os", "math", "json", "simple_calculator", "sample_package"]
for module in sample_modules:
    location = find_module_location(module)
    print(f"  {module}: {location}")

# 10. BEST PRACTICES AND CONVENTIONS
print("\n10. BEST PRACTICES AND CONVENTIONS")
print("-" * 35)

print("✅ Best Practices for Modules and Packages:")
print()

print("1. Import Organization:")
print("   # Standard library imports")
print("   import os")
print("   import sys")
print("   from pathlib import Path")
print()
print("   # Third-party imports")
print("   import numpy as np")
print("   import pandas as pd")
print()
print("   # Local application imports")
print("   from mypackage import mymodule")
print("   from . import sibling_module")

print("\n2. Naming Conventions:")
print("   - Modules: lowercase_with_underscores")
print("   - Packages: lowercase (short names)")
print("   - Classes: CapitalizedWords")
print("   - Functions: lowercase_with_underscores")

print("\n3. Module Structure:")
print("   - Docstring at the top")
print("   - Imports after docstring")
print("   - Constants in UPPER_CASE")
print("   - Classes and functions")
print("   - if __name__ == '__main__': block")

print("\n4. Package Structure:")
print("   - Always include __init__.py")
print("   - Use __all__ to control exports")
print("   - Group related functionality")
print("   - Clear hierarchy and dependencies")

print("\n5. Documentation:")
print("   - Module-level docstrings")
print("   - Function/class docstrings")
print("   - README files for packages")
print("   - Version information")

# 11. PRACTICAL EXAMPLE: CREATING A CLI TOOL
print("\n11. PRACTICAL EXAMPLE: CREATING A CLI TOOL")
print("-" * 42)

# Create a simple CLI tool using our package
cli_tool_content = '''#!/usr/bin/env python3
"""
Simple CLI Tool using sample_package
===================================

Usage:
  python cli_tool.py calc 5 + 3
  python cli_tool.py text "Hello World" reverse
  python cli_tool.py data save '{"key": "value"}' data.json
"""

import sys
import json
from sample_package import Calculator, TextProcessor, DataHandler

def main():
    """Main CLI function"""
    if len(sys.argv) < 2:
        print(__doc__)
        return
    
    command = sys.argv[1].lower()
    
    try:
        if command == "calc":
            handle_calculator(sys.argv[2:])
        elif command == "text":
            handle_text_processing(sys.argv[2:])
        elif command == "data":
            handle_data_operations(sys.argv[2:])
        else:
            print(f"Unknown command: {command}")
            print(__doc__)
    
    except Exception as e:
        print(f"Error: {e}")

def handle_calculator(args):
    """Handle calculator operations"""
    if len(args) < 3:
        print("Usage: calc <num1> <op> <num2>")
        return
    
    calc = Calculator()
    num1 = float(args[0])
    op = args[1]
    num2 = float(args[2])
    
    if op == "+":
        result = calc.add(num1, num2)
    elif op == "-":
        result = calc.subtract(num1, num2)
    elif op == "*":
        result = calc.multiply(num1, num2)
    elif op == "/":
        result = calc.divide(num1, num2)
    else:
        print(f"Unknown operation: {op}")
        return
    
    print(f"Result: {result}")

def handle_text_processing(args):
    """Handle text processing operations"""
    if len(args) < 2:
        print("Usage: text <text> <operation>")
        return
    
    processor = TextProcessor()
    text = args[0]
    operation = args[1].lower()
    
    if operation == "reverse":
        result = processor.reverse_words(text)
    elif operation == "count":
        result = processor.word_count(text)
    elif operation == "clean":
        result = processor.clean_text(text)
    elif operation == "capitalize":
        result = processor.capitalize_words(text)
    else:
        print(f"Unknown operation: {operation}")
        return
    
    print(f"Result: {result}")

def handle_data_operations(args):
    """Handle data operations"""
    if len(args) < 3:
        print("Usage: data <operation> <data> <filename>")
        return
    
    handler = DataHandler()
    operation = args[0].lower()
    data_str = args[1]
    filename = args[2]
    
    if operation == "save":
        try:
            data = json.loads(data_str)
            if handler.save_json(data, filename):
                print(f"Data saved to {filename}")
            else:
                print("Failed to save data")
        except json.JSONDecodeError:
            print("Invalid JSON data")
    
    elif operation == "load":
        data = handler.load_json(filename)
        if data:
            print(f"Loaded data: {json.dumps(data, indent=2)}")
        else:
            print("Failed to load data")
    
    else:
        print(f"Unknown operation: {operation}")

if __name__ == "__main__":
    main()
'''

# Write CLI tool
with open("cli_tool.py", "w") as f:
    f.write(cli_tool_content)

print("✅ Created cli_tool.py - A command-line interface using our package")
print("\nExample usage:")
print("  python cli_tool.py calc 5 + 3")
print("  python cli_tool.py text 'Hello World' reverse")
print("  python cli_tool.py data save '{\"test\": \"data\"}' output.json")

# 12. CLEANUP AND SUMMARY
print("\n12. MODULE EXPLORATION SUMMARY")
print("-" * 30)

print("📦 Files created in this demo:")
created_files = [
    "simple_calculator.py",
    "sample_package/__init__.py",
    "sample_package/math_utils.py", 
    "sample_package/string_utils.py",
    "sample_package/data_utils.py",
    "cli_tool.py",
    "example.txt",
    "test_data.json"
]

for file in created_files:
    file_path = Path(file)
    if file_path.exists():
        print(f"  ✅ {file}")
    else:
        print(f"  ❌ {file} (not found)")

print("\n🎯 Key Concepts Demonstrated:")
print("  1. ✅ Basic module imports (import, from, as)")
print("  2. ✅ Built-in module exploration")
print("  3. ✅ Module attributes and introspection")
print("  4. ✅ Creating custom modules")
print("  5. ✅ Dynamic and conditional imports")
print("  6. ✅ Package creation and structure")
print("  7. ✅ Using custom packages")
print("  8. ✅ Advanced import techniques")
print("  9. ✅ Module search path understanding")
print("  10. ✅ Best practices and conventions")
print("  11. ✅ Practical CLI tool creation")

print("\n🚀 Next Steps:")
print("  - Explore third-party packages with pip")
print("  - Learn about virtual environments")
print("  - Study package distribution (setup.py, pyproject.toml)")
print("  - Practice organizing larger projects")

print("\n" + "="*50)
print("✅ Contoh modules dan packages selesai!")
print("📚 Lanjutkan ke exercises.py untuk latihan.")
print("="*50)