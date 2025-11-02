# Module 2: Array Indexing and Slicing

Welcome to Module 2 of the NumPy and Pandas Basics course! In this module, you'll master the art of accessing and manipulating data within NumPy arrays using indexing and slicing techniques.

## 🎯 Learning Objectives

By the end of this module, you will be able to:

### Core Indexing Skills

- Access individual elements in 1D, 2D, and multi-dimensional arrays
- Use negative indexing to access elements from the end
- Extract subarrays using basic slicing notation
- Apply advanced slicing with step values

### Advanced Indexing Techniques

- Implement boolean (logical) indexing for conditional data selection
- Use fancy indexing with arrays of indices
- Combine multiple indexing methods for complex data extraction
- Understand the difference between views and copies

### Practical Applications

- Filter data based on multiple conditions
- Extract specific rows, columns, and subsets from datasets
- Modify array elements and subarrays efficiently
- Apply indexing techniques to real-world data analysis scenarios

## 📚 Module Content

### 1. Basic Indexing (⭐)

- **Single Element Access**: Accessing individual elements in arrays
- **Negative Indexing**: Using negative indices to count from the end
- **Multi-dimensional Indexing**: Accessing elements in 2D and 3D arrays
- **Index Bounds**: Understanding array boundaries and error handling

### 2. Array Slicing (⭐⭐)

- **Basic Slicing**: Using `start:stop:step` notation
- **Omitting Parameters**: Default values for start, stop, and step
- **Multi-dimensional Slicing**: Slicing across multiple axes
- **Slice Assignment**: Modifying array sections using slices

### 3. Boolean Indexing (⭐⭐)

- **Logical Conditions**: Creating boolean masks with comparison operators
- **Multiple Conditions**: Combining conditions with `&`, `|`, and `~`
- **Conditional Selection**: Extracting elements that meet specific criteria
- **Data Filtering**: Practical applications in data analysis

### 4. Fancy Indexing (⭐⭐⭐)

- **Index Arrays**: Using arrays of indices for selection
- **Multi-dimensional Fancy Indexing**: Advanced indexing techniques
- **Index Broadcasting**: Understanding how indices are broadcasted
- **Performance Considerations**: When to use fancy vs. boolean indexing

### 5. Views vs Copies (⭐⭐)

- **Memory Management**: Understanding when NumPy creates copies
- **View Behavior**: How slicing creates views of original data
- **Copy Operations**: Explicit copying with `.copy()` method
- **Modification Effects**: How changes propagate between views and originals

### 6. Advanced Slicing Techniques (⭐⭐⭐)

- **Ellipsis (`...`)**: Simplifying multi-dimensional slicing
- **newaxis**: Adding new dimensions to arrays
- **Complex Slicing Patterns**: Combining different indexing methods
- **Performance Optimization**: Efficient indexing strategies

## 🛠️ Practical Applications

### Data Selection and Filtering

```python
# Example: Selecting high-performance students
grades = np.array([[85, 92, 78], [95, 88, 91], [76, 84, 89]])
high_performers = grades[grades > 90]  # Boolean indexing
top_students = grades[[0, 1], :]       # Fancy indexing
```

### Data Cleaning and Preprocessing

```python
# Example: Removing outliers from temperature data
temperatures = np.array([22, 25, 28, 150, 30, 27])  # 150°C is an outlier
clean_temps = temperatures[temperatures < 50]  # Remove unrealistic values
```

### Time Series Analysis

```python
# Example: Extracting specific time periods
daily_sales = np.array([...])  # 365 days of sales data
q1_sales = daily_sales[0:90]    # First quarter
weekends = daily_sales[5::7]    # Every 7th day starting from day 6
```

### Matrix Operations

```python
# Example: Extracting diagonal elements
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
diagonal = matrix[[0, 1, 2], [0, 1, 2]]  # Main diagonal
anti_diagonal = matrix[[0, 1, 2], [2, 1, 0]]  # Anti-diagonal
```

## 📁 Files in This Module

### Core Learning Materials

- **`README.md`** - This comprehensive guide
- **`examples.ipynb`** - Interactive examples and demonstrations
- **`exercises.ipynb`** - Practice problems with varying difficulty
- **`solutions.ipynb`** - Complete solutions with detailed explanations

### What You'll Practice

1. **Basic Indexing Exercises** - Single and multi-dimensional element access
2. **Slicing Challenges** - Complex slicing patterns and techniques
3. **Boolean Logic Problems** - Conditional data selection and filtering
4. **Real-world Scenarios** - Student grades, sales data, scientific measurements
5. **Performance Comparisons** - Efficient vs. inefficient indexing methods

## 🔗 Prerequisites

Before starting this module, ensure you have completed:

- **Module 1: NumPy Introduction** - Understanding of array creation and basic operations
- **Python Basics** - Lists, tuples, and basic indexing concepts
- **Logical Operators** - Understanding of `and`, `or`, `not` operations

### Required Knowledge

```python
# You should be comfortable with:
arr = np.array([1, 2, 3, 4, 5])
print(arr.shape, arr.dtype)  # Array attributes
result = arr * 2             # Basic operations
```

## 🚀 Getting Started

### Quick Start Example

```python
import numpy as np

# Create a sample dataset
data = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# Basic indexing
element = data[1, 2]        # Get element at row 1, column 2
row = data[1, :]            # Get entire second row
col = data[:, 2]            # Get entire third column

# Boolean indexing
large_values = data[data > 5]  # Get all values greater than 5

# Fancy indexing
specific_elements = data[[0, 2], [1, 0]]  # Get elements at (0,1) and (2,0)

print("Ready to dive deeper into indexing and slicing!")
```

## 💡 Key Concepts to Master

### 1. Index Fundamentals

- **Zero-based indexing**: Arrays start at index 0
- **Negative indexing**: -1 refers to the last element
- **Multi-dimensional coordinates**: `[row, column]` for 2D arrays

### 2. Slicing Syntax

- **Basic format**: `start:stop:step`
- **Default values**: `[:]` selects everything
- **Step sizes**: `[::2]` selects every second element

### 3. Boolean Logic

- **Comparison operators**: `>`, `<`, `==`, `!=`, `>=`, `<=`
- **Logical operators**: `&` (and), `|` (or), `~` (not)
- **Condition chaining**: Multiple conditions for complex filtering

### 4. Memory Efficiency

- **Views vs copies**: Understanding when data is duplicated
- **In-place operations**: Modifying arrays without creating copies
- **Memory optimization**: Choosing the right indexing method

## 🎯 Learning Path

### Beginner Level (⭐)

1. Master basic element access and negative indexing
2. Learn fundamental slicing with `start:stop:step`
3. Practice with 1D and 2D arrays
4. Understand index error handling

### Intermediate Level (⭐⭐)

1. Implement boolean indexing for data filtering
2. Combine multiple indexing techniques
3. Work with real-world datasets
4. Understand views vs copies

### Advanced Level (⭐⭐⭐)

1. Master fancy indexing and broadcasting
2. Optimize performance with efficient indexing
3. Handle complex multi-dimensional scenarios
4. Apply advanced slicing patterns

## 🔧 Common Patterns and Best Practices

### Efficient Data Selection

```python
# Good: Boolean indexing for conditions
valid_data = data[data > threshold]

# Better: Combined conditions
filtered_data = data[(data > min_val) & (data < max_val)]

# Best: Using np.where for conditional selection
result = np.where(condition, data, alternative_value)
```

### Safe Indexing Practices

```python
# Always check array bounds
if index < len(array):
    value = array[index]

# Use .get() equivalent for safe access
value = array[index] if 0 <= index < len(array) else default_value
```

## 🏆 Module Goals

By completing this module, you'll have the skills to:

- **Extract any subset** of data from NumPy arrays efficiently
- **Filter datasets** based on complex logical conditions
- **Manipulate array sections** without affecting the original data structure
- **Optimize memory usage** by understanding views and copies
- **Apply indexing techniques** to solve real-world data analysis problems

## 🔄 Next Steps

After mastering this module, you'll be ready for:

- **Module 3: Mathematical Operations** - Advanced array computations
- **Module 4: Broadcasting** - Efficient operations across different array shapes
- **Module 5: Introduction to Pandas** - Moving from NumPy to structured data analysis

---

**Ready to become an indexing and slicing expert?** Open `examples.ipynb` to start your journey with interactive demonstrations, then challenge yourself with `exercises.ipynb`!

_Remember: Mastering indexing and slicing is crucial for efficient data manipulation in NumPy and forms the foundation for advanced data science techniques._
