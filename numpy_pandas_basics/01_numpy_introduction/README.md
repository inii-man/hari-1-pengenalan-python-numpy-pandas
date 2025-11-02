# Module 1: NumPy Introduction

## 🎯 Learning Objectives

After completing this module, you will be able to:

- Understand what NumPy is and why it's essential for data science
- Install and import NumPy properly
- Create NumPy arrays using various methods
- Understand the difference between NumPy arrays and Python lists
- Perform basic array operations and manipulations
- Work with different array data types
- Understand array attributes and properties

## 📚 What is NumPy?

**NumPy (Numerical Python)** is the fundamental package for scientific computing in Python. It provides:

- **Powerful N-dimensional array object** (ndarray)
- **Broadcasting functions** for efficient operations
- **Mathematical functions** for arrays
- **Tools for integrating** with C/C++ and Fortran code
- **Linear algebra, Fourier transform, and random number capabilities**

### Why NumPy?

1. **Performance**: NumPy arrays are much faster than Python lists
2. **Memory Efficient**: Uses less memory than Python lists
3. **Vectorization**: Perform operations on entire arrays without loops
4. **Foundation**: Base for pandas, scikit-learn, and other data science libraries

## 🚀 Getting Started

### Installation

```bash
# Using pip
pip install numpy

# Using conda
conda install numpy

# For complete data science stack
pip install numpy pandas matplotlib jupyter
```

### Basic Import

```python
import numpy as np  # Standard convention
```

## 📊 NumPy Arrays vs Python Lists

| Feature    | Python List | NumPy Array       |
| ---------- | ----------- | ----------------- |
| Speed      | Slower      | Much Faster       |
| Memory     | More memory | Less memory       |
| Data Types | Mixed types | Homogeneous       |
| Operations | Limited     | Vectorized        |
| Dimensions | 1D only     | Multi-dimensional |

## 🔧 Array Creation Methods

### 1. From Python Lists

```python
# 1D array
arr1d = np.array([1, 2, 3, 4, 5])

# 2D array
arr2d = np.array([[1, 2, 3], [4, 5, 6]])

# 3D array
arr3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
```

### 2. Built-in Functions

```python
# Zeros and ones
zeros = np.zeros((3, 4))        # 3x4 array of zeros
ones = np.ones((2, 3))          # 2x3 array of ones
full = np.full((2, 2), 7)       # 2x2 array filled with 7

# Identity matrix
identity = np.eye(3)            # 3x3 identity matrix

# Range arrays
arange = np.arange(0, 10, 2)    # [0, 2, 4, 6, 8]
linspace = np.linspace(0, 1, 5) # 5 evenly spaced values from 0 to 1
```

### 3. Random Arrays

```python
# Random values
random = np.random.random((2, 3))     # Random values between 0 and 1
randint = np.random.randint(1, 10, (3, 3))  # Random integers
normal = np.random.normal(0, 1, (2, 4))     # Normal distribution
```

## 🏗️ Array Attributes

Every NumPy array has important attributes:

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

print(arr.shape)    # (2, 3) - dimensions
print(arr.size)     # 6 - total number of elements
print(arr.ndim)     # 2 - number of dimensions
print(arr.dtype)    # int64 - data type
print(arr.itemsize) # 8 - size of each element in bytes
print(arr.nbytes)   # 48 - total bytes consumed
```

## 🔢 Data Types

NumPy supports many data types:

```python
# Integer types
int8_arr = np.array([1, 2, 3], dtype=np.int8)     # 8-bit integer
int32_arr = np.array([1, 2, 3], dtype=np.int32)   # 32-bit integer

# Float types
float32_arr = np.array([1.1, 2.2, 3.3], dtype=np.float32)
float64_arr = np.array([1.1, 2.2, 3.3], dtype=np.float64)

# Boolean
bool_arr = np.array([True, False, True], dtype=np.bool_)

# String
str_arr = np.array(['a', 'b', 'c'], dtype='U1')
```

### Type Conversion

```python
# Convert between types
int_arr = np.array([1, 2, 3])
float_arr = int_arr.astype(np.float64)
str_arr = int_arr.astype(str)
```

## 🔄 Array Operations

### Basic Math Operations

```python
arr = np.array([1, 2, 3, 4])

# Element-wise operations
print(arr + 5)      # [6, 7, 8, 9]
print(arr * 2)      # [2, 4, 6, 8]
print(arr ** 2)     # [1, 4, 9, 16]
print(np.sqrt(arr)) # [1, 1.414, 1.732, 2]
```

### Array-to-Array Operations

```python
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

print(arr1 + arr2)  # [5, 7, 9]
print(arr1 * arr2)  # [4, 10, 18]
print(arr1 @ arr2)  # 32 (dot product)
```

## 📐 Array Reshaping

```python
# Reshape arrays
arr = np.arange(12)           # [0, 1, 2, ..., 11]
reshaped = arr.reshape(3, 4)  # 3x4 matrix

# Flatten arrays
flattened = reshaped.flatten()  # Back to 1D
ravel = reshaped.ravel()        # Another way to flatten
```

## 🎯 Key Concepts to Remember

1. **Vectorization**: Operations on entire arrays without explicit loops
2. **Broadcasting**: Arithmetic operations between arrays of different shapes
3. **Memory Layout**: NumPy arrays are stored in contiguous memory
4. **Data Types**: Consistent data types enable performance optimizations
5. **Views vs Copies**: Understanding when arrays share memory

## 📝 Best Practices

1. **Always specify data types** when performance matters
2. **Use vectorized operations** instead of Python loops
3. **Preallocate arrays** when size is known
4. **Use appropriate array creation methods** for your use case
5. **Profile your code** to identify bottlenecks

## 🔍 Common Mistakes to Avoid

1. **Using Python lists** when NumPy arrays would be more efficient
2. **Forgetting to import NumPy** with the standard `np` alias
3. **Creating arrays** without considering data types
4. **Using loops** when vectorized operations are available
5. **Not understanding** the difference between views and copies

---

## 📚 What's Next?

In the next module, we'll dive deeper into:

- **Advanced array indexing and slicing**
- **Boolean indexing and fancy indexing**
- **Array concatenation and splitting**
- **Working with multi-dimensional arrays**

---

Ready to explore some hands-on examples? Open `examples.ipynb` to start coding with NumPy!
