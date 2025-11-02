# 📚 NumPy Cheat Sheet

## 🎯 Array Creation

### Basic Arrays

```python
import numpy as np

# From list
arr = np.array([1, 2, 3, 4, 5])

# 2D array
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])

# Range
arr_range = np.arange(0, 10, 2)  # [0, 2, 4, 6, 8]

# Linspace (evenly spaced)
arr_lin = np.linspace(0, 10, 5)  # 5 numbers from 0 to 10

# Zeros
zeros = np.zeros((3, 4))  # 3x4 array of zeros

# Ones
ones = np.ones((2, 3))  # 2x3 array of ones

# Identity matrix
identity = np.eye(3)  # 3x3 identity matrix

# Empty array
empty = np.empty((2, 2))  # Uninitialized 2x2 array

# Full (fill with value)
full = np.full((2, 3), 7)  # 2x3 array filled with 7

# Random
random = np.random.rand(3, 4)  # 3x4 random values [0, 1)
randint = np.random.randint(0, 10, (3, 3))  # 3x3 random integers
```

## 🔍 Array Properties

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

arr.shape       # (2, 3) - dimensions
arr.size        # 6 - total elements
arr.ndim        # 2 - number of dimensions
arr.dtype       # dtype('int64') - data type
arr.itemsize    # 8 - size of each element in bytes
arr.nbytes      # 48 - total bytes consumed
```

## 📊 Array Operations

### Arithmetic Operations

```python
a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

a + b           # [6, 8, 10, 12]
a - b           # [-4, -4, -4, -4]
a * b           # [5, 12, 21, 32]
a / b           # [0.2, 0.33, 0.43, 0.5]
a ** 2          # [1, 4, 9, 16]
a + 10          # [11, 12, 13, 14]
a * 2           # [2, 4, 6, 8]
```

### Mathematical Functions

```python
arr = np.array([1, 2, 3, 4, 5])

np.sqrt(arr)        # Square root
np.exp(arr)         # Exponential
np.log(arr)         # Natural log
np.log10(arr)       # Log base 10
np.sin(arr)         # Sine
np.cos(arr)         # Cosine
np.abs(arr)         # Absolute value
np.round(arr, 2)    # Round to 2 decimals
np.floor(arr)       # Floor
np.ceil(arr)        # Ceiling
```

## 📈 Statistical Operations

```python
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])

# Basic stats
np.mean(arr)        # Mean (average)
np.median(arr)      # Median
np.std(arr)         # Standard deviation
np.var(arr)         # Variance
np.min(arr)         # Minimum
np.max(arr)         # Maximum
np.sum(arr)         # Sum
np.prod(arr)        # Product

# Percentiles
np.percentile(arr, 25)   # 25th percentile
np.percentile(arr, 50)   # 50th percentile (median)
np.percentile(arr, 75)   # 75th percentile

# With axis (for 2D arrays)
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
np.mean(arr_2d, axis=0)   # Mean along columns
np.mean(arr_2d, axis=1)   # Mean along rows
np.sum(arr_2d, axis=0)    # Sum along columns
```

## 🎯 Indexing & Slicing

```python
arr = np.array([10, 20, 30, 40, 50])

# Basic indexing
arr[0]          # 10 - first element
arr[-1]         # 50 - last element
arr[1:4]        # [20, 30, 40] - slice

# 2D indexing
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
arr_2d[0, 0]    # 1 - element at row 0, col 0
arr_2d[1, 2]    # 6 - element at row 1, col 2
arr_2d[0, :]    # [1, 2, 3] - first row
arr_2d[:, 0]    # [1, 4, 7] - first column
arr_2d[0:2, 1:3]  # [[2, 3], [5, 6]] - subarray

# Boolean indexing
arr = np.array([1, 2, 3, 4, 5])
arr[arr > 3]    # [4, 5] - elements > 3
arr[(arr > 2) & (arr < 5)]  # [3, 4] - between 2 and 5

# Fancy indexing
arr[[0, 2, 4]]  # [1, 3, 5] - select indices 0, 2, 4
```

## 🔄 Array Manipulation

### Reshaping

```python
arr = np.array([1, 2, 3, 4, 5, 6])

arr.reshape(2, 3)       # [[1,2,3], [4,5,6]]
arr.reshape(3, 2)       # [[1,2], [3,4], [5,6]]
arr.reshape(-1, 1)      # Column vector
arr.flatten()           # [1, 2, 3, 4, 5, 6]
arr.ravel()             # [1, 2, 3, 4, 5, 6] (faster)
```

### Transposing

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

arr.T               # Transpose
np.transpose(arr)   # Also transpose
```

### Stacking

```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

np.vstack([a, b])   # Vertical stack [[1,2,3], [4,5,6]]
np.hstack([a, b])   # Horizontal stack [1,2,3,4,5,6]
np.column_stack([a, b])  # Stack as columns
np.concatenate([a, b])   # Concatenate [1,2,3,4,5,6]
```

### Splitting

```python
arr = np.array([1, 2, 3, 4, 5, 6])

np.split(arr, 3)        # Split into 3 equal parts
np.array_split(arr, 4)  # Split into 4 (unequal OK)
```

## 🔢 Linear Algebra

```python
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

# Matrix multiplication
np.dot(a, b)        # Dot product
a @ b               # Matrix multiplication (Python 3.5+)

# Matrix operations
np.linalg.det(a)    # Determinant
np.linalg.inv(a)    # Inverse
np.linalg.eig(a)    # Eigenvalues and eigenvectors
np.trace(a)         # Trace (sum of diagonal)

# Vector operations
v1 = np.array([1, 2, 3])
v2 = np.array([4, 5, 6])
np.dot(v1, v2)      # Dot product: 32
np.cross(v1, v2)    # Cross product
np.linalg.norm(v1)  # Vector norm (length)
```

## 🎲 Random Numbers

```python
# Random floats [0, 1)
np.random.rand(3, 4)        # 3x4 array

# Random integers
np.random.randint(0, 10, (3, 3))  # 3x3, values 0-9

# Random from normal distribution
np.random.randn(3, 4)       # Mean=0, std=1

# Random choice
np.random.choice([1, 2, 3, 4, 5], size=3)

# Shuffle
arr = np.array([1, 2, 3, 4, 5])
np.random.shuffle(arr)

# Set seed for reproducibility
np.random.seed(42)
```

## 🔄 Broadcasting

```python
# Broadcasting allows operations on arrays of different shapes
a = np.array([[1, 2, 3],
              [4, 5, 6]])  # Shape (2, 3)
b = np.array([10, 20, 30])  # Shape (3,)

a + b  # [[11, 22, 33],
       #  [14, 25, 36]]

# Scalar broadcasting
arr = np.array([[1, 2], [3, 4]])
arr * 10  # [[10, 20], [30, 40]]
```

## 💡 Useful Functions

```python
# Unique values
arr = np.array([1, 2, 2, 3, 3, 3])
np.unique(arr)  # [1, 2, 3]
np.unique(arr, return_counts=True)  # Values and counts

# Where condition
arr = np.array([1, 2, 3, 4, 5])
np.where(arr > 3)  # Indices where condition is True
np.where(arr > 3, arr, 0)  # Replace values not matching

# Sorting
arr = np.array([3, 1, 4, 1, 5])
np.sort(arr)  # [1, 1, 3, 4, 5]
np.argsort(arr)  # Indices that would sort array

# Clip values
arr = np.array([1, 2, 3, 4, 5])
np.clip(arr, 2, 4)  # [2, 2, 3, 4, 4]

# Replace
arr = np.array([1, 2, 3, 4, 5])
arr[arr > 3] = 0  # [1, 2, 3, 0, 0]

# Any/All
arr = np.array([True, False, True])
np.any(arr)  # True (at least one True)
np.all(arr)  # False (not all True)
```

## 📊 Array Comparison

```python
a = np.array([1, 2, 3, 4, 5])
b = np.array([1, 2, 0, 4, 6])

a == b  # [True, True, False, True, False]
a > b   # [False, False, True, False, False]
a >= 3  # [False, False, True, True, True]

# Array equality
np.array_equal(a, b)  # False
np.allclose(a, b)     # Check if approximately equal
```

## 🎯 Common Patterns

### Find indices of max/min

```python
arr = np.array([10, 25, 15, 30, 20])
np.argmax(arr)  # 3 (index of max)
np.argmin(arr)  # 0 (index of min)
```

### Count non-zero

```python
arr = np.array([0, 1, 2, 0, 3])
np.count_nonzero(arr)  # 3
```

### Binning data

```python
arr = np.array([1, 5, 10, 15, 20])
bins = np.array([0, 5, 10, 15, 20])
np.digitize(arr, bins)  # Bin indices
```

### Correlation

```python
a = np.array([1, 2, 3, 4, 5])
b = np.array([2, 4, 5, 7, 8])
np.corrcoef(a, b)  # Correlation matrix
```

---

## 🚀 Quick Reference

### Most Used Operations

```python
# Creation
np.array([1,2,3])
np.arange(10)
np.zeros((3,4))
np.ones((2,3))

# Stats
arr.mean()
arr.std()
arr.min()
arr.max()

# Indexing
arr[0]
arr[1:3]
arr[arr > 5]

# Reshape
arr.reshape(3, 4)
arr.flatten()

# Operations
arr + 10
arr * 2
arr @ other  # Matrix mult
```

---

**Pro Tips:**

- Always use NumPy for large numerical operations (100x faster than Python lists)
- Use vectorized operations instead of loops
- Check array shape with `.shape` before operations
- Use broadcasting to avoid explicit loops
- Set `np.random.seed()` for reproducible results
