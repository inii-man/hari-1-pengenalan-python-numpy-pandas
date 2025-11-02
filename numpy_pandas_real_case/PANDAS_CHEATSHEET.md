# 📊 Pandas Cheat Sheet

## 🎯 Series & DataFrame Creation

### Series (1D)

```python
import pandas as pd
import numpy as np

# From list
s = pd.Series([1, 2, 3, 4, 5])

# From dict
s = pd.Series({'a': 1, 'b': 2, 'c': 3})

# From array
s = pd.Series(np.array([1, 2, 3, 4]))

# With custom index
s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
```

### DataFrame (2D)

```python
# From dict
df = pd.DataFrame({
    'Name': ['John', 'Anna', 'Peter'],
    'Age': [28, 24, 35],
    'City': ['New York', 'Paris', 'Berlin']
})

# From list of dicts
df = pd.DataFrame([
    {'Name': 'John', 'Age': 28},
    {'Name': 'Anna', 'Age': 24}
])

# From 2D array
df = pd.DataFrame(np.array([[1, 2], [3, 4]]),
                  columns=['A', 'B'])

# From Series
df = pd.DataFrame({
    'col1': pd.Series([1, 2, 3]),
    'col2': pd.Series([4, 5, 6])
})
```

## 📂 Reading & Writing Data

### CSV Files

```python
# Read CSV
df = pd.read_csv('file.csv')
df = pd.read_csv('file.csv', sep=';')  # Custom separator
df = pd.read_csv('file.csv', index_col=0)  # Set index column
df = pd.read_csv('file.csv', nrows=100)  # Read first 100 rows
df = pd.read_csv('file.csv', usecols=['A', 'B'])  # Select columns

# Write CSV
df.to_csv('output.csv')
df.to_csv('output.csv', index=False)  # Without index
df.to_csv('output.csv', sep='\t')  # Tab-separated
```

### Excel Files

```python
# Read Excel
df = pd.read_excel('file.xlsx')
df = pd.read_excel('file.xlsx', sheet_name='Sheet1')

# Write Excel
df.to_excel('output.xlsx', index=False)
```

### JSON Files

```python
# Read JSON
df = pd.read_json('file.json')

# Write JSON
df.to_json('output.json')
```

## 🔍 Viewing Data

```python
# Display options
pd.set_option('display.max_rows', 100)
pd.set_option('display.max_columns', 50)
pd.set_option('display.width', 1000)

# View data
df.head()           # First 5 rows
df.head(10)         # First 10 rows
df.tail()           # Last 5 rows
df.sample(5)        # Random 5 rows

# Data info
df.shape            # (rows, columns)
df.info()           # Data types, memory usage
df.describe()       # Statistical summary
df.dtypes           # Column data types
df.columns          # Column names
df.index            # Index
df.values           # NumPy array of values
df.memory_usage()   # Memory usage per column
```

## 📊 Selecting Data

### Column Selection

```python
df['column_name']           # Single column (Series)
df[['col1', 'col2']]        # Multiple columns (DataFrame)

# Attribute access (if column name is valid identifier)
df.column_name
```

### Row Selection

```python
# By index position
df.iloc[0]              # First row
df.iloc[0:5]            # First 5 rows
df.iloc[[0, 2, 4]]      # Specific rows

# By index label
df.loc[0]               # Row with index 0
df.loc[0:5]             # Rows 0 through 5 (inclusive)
df.loc[[0, 2, 4]]       # Specific rows

# By condition
df[df['Age'] > 25]      # Rows where Age > 25
df[df['City'] == 'Paris']  # Rows where City is Paris
```

### Cell Selection

```python
# Single cell
df.iloc[0, 1]           # Row 0, column 1
df.loc[0, 'Name']       # Row 0, column 'Name'

# Multiple cells
df.iloc[0:5, 0:3]       # First 5 rows, first 3 columns
df.loc[0:5, ['Name', 'Age']]  # Rows 0-5, specific columns
```

## 🔎 Filtering Data

```python
# Single condition
df[df['Age'] > 25]
df[df['City'] == 'Paris']

# Multiple conditions (AND)
df[(df['Age'] > 25) & (df['City'] == 'Paris')]

# Multiple conditions (OR)
df[(df['Age'] > 25) | (df['Age'] < 20)]

# NOT condition
df[~(df['Age'] > 25)]

# isin() for multiple values
df[df['City'].isin(['Paris', 'Berlin'])]

# String methods
df[df['Name'].str.contains('John')]
df[df['Name'].str.startswith('A')]
df[df['Name'].str.endswith('n')]

# Between
df[df['Age'].between(20, 30)]

# Null values
df[df['Age'].isnull()]
df[df['Age'].notnull()]
```

## 🛠️ Data Manipulation

### Adding Columns

```python
# New column from calculation
df['Age_Plus_10'] = df['Age'] + 10

# New column from condition
df['Adult'] = df['Age'] >= 18

# From function
df['Name_Length'] = df['Name'].apply(len)
df['Name_Upper'] = df['Name'].apply(lambda x: x.upper())

# Insert at specific position
df.insert(1, 'NewCol', [1, 2, 3])
```

### Modifying Columns

```python
# Rename columns
df.rename(columns={'old_name': 'new_name'}, inplace=True)
df.columns = ['Col1', 'Col2', 'Col3']

# Change data type
df['Age'] = df['Age'].astype(float)
df['Date'] = pd.to_datetime(df['Date'])

# Replace values
df['City'].replace('Paris', 'Paris, France', inplace=True)
df.replace({'Paris': 'Paris, FR', 'Berlin': 'Berlin, DE'}, inplace=True)
```

### Deleting Data

```python
# Drop columns
df.drop('column_name', axis=1, inplace=True)
df.drop(['col1', 'col2'], axis=1, inplace=True)

# Drop rows
df.drop(0, axis=0, inplace=True)  # Drop row with index 0
df.drop([0, 1, 2], axis=0, inplace=True)

# Drop by condition
df = df[df['Age'] > 0]  # Keep only rows where Age > 0

# Drop duplicates
df.drop_duplicates(inplace=True)
df.drop_duplicates(subset=['Name'], inplace=True)
```

## 🧹 Handling Missing Data

```python
# Check for missing data
df.isnull()             # Boolean DataFrame
df.isnull().sum()       # Count per column
df.isna()               # Same as isnull()

# Drop missing data
df.dropna()             # Drop rows with any NaN
df.dropna(how='all')    # Drop rows where all values are NaN
df.dropna(subset=['Age'])  # Drop rows with NaN in 'Age'
df.dropna(axis=1)       # Drop columns with any NaN

# Fill missing data
df.fillna(0)            # Fill with 0
df.fillna({'Age': 0, 'City': 'Unknown'})  # Fill by column
df['Age'].fillna(df['Age'].mean())  # Fill with mean
df.fillna(method='ffill')  # Forward fill
df.fillna(method='bfill')  # Backward fill

# Interpolate
df.interpolate()        # Linear interpolation
```

## 📈 Grouping & Aggregating

### GroupBy

```python
# Group by single column
df.groupby('City').mean()
df.groupby('City').sum()
df.groupby('City').count()
df.groupby('City').size()

# Group by multiple columns
df.groupby(['City', 'Age']).mean()

# Multiple aggregations
df.groupby('City').agg({
    'Age': ['mean', 'min', 'max'],
    'Salary': 'sum'
})

# Custom aggregations
df.groupby('City').agg({
    'Age': lambda x: x.max() - x.min()
})

# Named aggregations
df.groupby('City').agg(
    avg_age=('Age', 'mean'),
    total_salary=('Salary', 'sum')
)
```

### Pivot Tables

```python
# Basic pivot
df.pivot(index='City', columns='Year', values='Sales')

# Pivot table with aggregation
df.pivot_table(
    values='Sales',
    index='City',
    columns='Year',
    aggfunc='mean'
)

# Multiple aggregations
df.pivot_table(
    values='Sales',
    index='City',
    columns='Year',
    aggfunc=['mean', 'sum']
)
```

## 🔗 Combining DataFrames

### Concatenate

```python
# Vertical concatenation (stack rows)
pd.concat([df1, df2])
pd.concat([df1, df2], ignore_index=True)

# Horizontal concatenation (stack columns)
pd.concat([df1, df2], axis=1)
```

### Merge (SQL-like joins)

```python
# Inner join
pd.merge(df1, df2, on='key')
pd.merge(df1, df2, on=['key1', 'key2'])

# Left join
pd.merge(df1, df2, on='key', how='left')

# Right join
pd.merge(df1, df2, on='key', how='right')

# Outer join
pd.merge(df1, df2, on='key', how='outer')

# Different column names
pd.merge(df1, df2, left_on='key1', right_on='key2')
```

### Join

```python
# Join on index
df1.join(df2)
df1.join(df2, how='left')
df1.join(df2, how='outer')
```

## 🔄 Sorting

```python
# Sort by column
df.sort_values('Age')
df.sort_values('Age', ascending=False)

# Sort by multiple columns
df.sort_values(['City', 'Age'])
df.sort_values(['City', 'Age'], ascending=[True, False])

# Sort by index
df.sort_index()
df.sort_index(ascending=False)
```

## 📊 Statistical Operations

```python
# Basic stats
df['Age'].mean()        # Mean
df['Age'].median()      # Median
df['Age'].mode()        # Mode
df['Age'].std()         # Standard deviation
df['Age'].var()         # Variance
df['Age'].min()         # Minimum
df['Age'].max()         # Maximum
df['Age'].sum()         # Sum
df['Age'].count()       # Count non-null values

# Quantiles
df['Age'].quantile(0.25)  # 25th percentile
df['Age'].quantile([0.25, 0.5, 0.75])

# Correlation
df.corr()               # Correlation matrix
df['Age'].corr(df['Salary'])  # Correlation between columns

# Value counts
df['City'].value_counts()
df['City'].value_counts(normalize=True)  # Proportions

# Unique values
df['City'].unique()     # Array of unique values
df['City'].nunique()    # Count of unique values
```

## 🎯 Apply Functions

```python
# Apply to Series
df['Age'].apply(lambda x: x * 2)
df['Name'].apply(len)
df['Name'].apply(str.upper)

# Apply to DataFrame (column-wise)
df.apply(lambda x: x.max() - x.min())

# Apply row-wise
df.apply(lambda row: row['Age'] + row['Years'], axis=1)

# Map (for Series)
df['City'].map({'Paris': 'FR', 'Berlin': 'DE'})

# Applymap (element-wise, deprecated, use map)
df.map(lambda x: x * 2)  # New way
```

## 🔢 String Operations

```python
# String methods (for object dtype)
df['Name'].str.lower()          # Lowercase
df['Name'].str.upper()          # Uppercase
df['Name'].str.title()          # Title case
df['Name'].str.len()            # Length
df['Name'].str.strip()          # Remove whitespace
df['Name'].str.contains('John') # Contains substring
df['Name'].str.startswith('J')  # Starts with
df['Name'].str.endswith('n')    # Ends with
df['Name'].str.replace('John', 'Jane')  # Replace
df['Name'].str.split(' ')       # Split

# Extract with regex
df['Email'].str.extract(r'([a-zA-Z]+)@')  # Extract before @
```

## 📅 DateTime Operations

```python
# Convert to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Extract components
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Day'] = df['Date'].dt.day
df['DayOfWeek'] = df['Date'].dt.dayofweek
df['DayName'] = df['Date'].dt.day_name()

# Date arithmetic
df['Date'] + pd.Timedelta(days=7)
df['Date'] - pd.Timedelta(weeks=1)

# Date range
date_range = pd.date_range('2023-01-01', '2023-12-31', freq='D')

# Resample time series
df.set_index('Date').resample('M').mean()  # Monthly mean
df.set_index('Date').resample('W').sum()   # Weekly sum
```

## 🎯 Index Operations

```python
# Set index
df.set_index('column_name', inplace=True)
df.set_index(['col1', 'col2'], inplace=True)  # Multi-index

# Reset index
df.reset_index(inplace=True)
df.reset_index(drop=True, inplace=True)  # Drop old index

# Rename index
df.index = ['a', 'b', 'c']
df.rename(index={0: 'first', 1: 'second'}, inplace=True)

# Sort index
df.sort_index()
```

## 💡 Useful Methods

```python
# Copy DataFrame
df_copy = df.copy()

# Get column as list
column_list = df['column'].tolist()

# Convert to dict
df.to_dict()
df.to_dict('records')  # List of dicts

# Convert to numpy
df.to_numpy()
df.values  # Also returns numpy array

# Transpose
df.T

# Sample data
df.sample(5)  # Random 5 rows
df.sample(frac=0.1)  # Random 10% of rows

# Rank
df['Age'].rank()

# Cumulative sum
df['Sales'].cumsum()

# Cumulative max
df['Sales'].cummax()

# Shift (lag/lead)
df['Sales'].shift(1)   # Lag by 1
df['Sales'].shift(-1)  # Lead by 1

# Diff (difference)
df['Sales'].diff()

# Rolling window
df['Sales'].rolling(window=7).mean()  # 7-day moving average
```

## 🎯 Common Patterns

### Remove outliers

```python
# IQR method
Q1 = df['Age'].quantile(0.25)
Q3 = df['Age'].quantile(0.75)
IQR = Q3 - Q1
df = df[(df['Age'] >= Q1 - 1.5*IQR) & (df['Age'] <= Q3 + 1.5*IQR)]
```

### Binning

```python
# Cut into bins
df['Age_Group'] = pd.cut(df['Age'], bins=[0, 18, 35, 60, 100])

# Custom labels
df['Age_Group'] = pd.cut(
    df['Age'],
    bins=[0, 18, 35, 60, 100],
    labels=['Child', 'Young Adult', 'Adult', 'Senior']
)

# Quantile-based binning
df['Age_Quartile'] = pd.qcut(df['Age'], q=4)
```

### One-hot encoding

```python
# Get dummies
pd.get_dummies(df['City'])
pd.get_dummies(df, columns=['City', 'Country'])
```

### Cross-tabulation

```python
pd.crosstab(df['City'], df['Age_Group'])
pd.crosstab(df['City'], df['Age_Group'], normalize=True)
```

## 🚀 Quick Reference

### Most Used Operations

```python
# Read data
pd.read_csv('file.csv')

# View
df.head()
df.info()
df.describe()

# Select
df['column']
df[df['Age'] > 25]
df.loc[0:5, ['Name', 'Age']]

# Manipulate
df['New'] = df['Old'] * 2
df.drop('column', axis=1)
df.fillna(0)

# Group
df.groupby('City').mean()
df.pivot_table(values='Sales', index='City')

# Merge
pd.merge(df1, df2, on='key')

# Save
df.to_csv('output.csv', index=False)
```

---

**Pro Tips:**

- Use `.copy()` to avoid modifying original DataFrames
- Set `inplace=True` carefully (can't undo)
- Use `.loc[]` for label-based indexing, `.iloc[]` for position-based
- Chain operations for cleaner code: `df.dropna().sort_values('Age').head(10)`
- Use `.query()` for readable filtering: `df.query('Age > 25 and City == "Paris"')`
- Avoid loops - use vectorized operations with `.apply()`, `.map()`, or direct column operations
- Check memory usage with `.memory_usage()` for large datasets
- Use `.sample()` to work with subset of large data during development
