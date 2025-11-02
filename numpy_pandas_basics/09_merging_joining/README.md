# Module 9: Merging and Joining Data

Learn to combine datasets like a pro!

## 🎯 Learning Objectives

- Merge DataFrames using different join types
- Concatenate data vertically and horizontally
- Join on indices and columns
- Handle merge conflicts

## 📚 Content Overview

- Inner, outer, left, right joins
- Merge vs join vs concat
- Multi-key merges
- Handling duplicate keys

## 🛠️ Key Functions

```python
pd.merge(df1, df2, on='key')
pd.concat([df1, df2])
df1.join(df2)
pd.merge(df1, df2, how='inner/outer/left/right')
```

## 📁 Files

- `examples.ipynb` - Interactive demonstrations
- `exercises.ipynb` - Practice problems
- `solutions.ipynb` - Complete solutions
