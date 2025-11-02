# 🚗 NumPy & Pandas Tutorial: BMW Sales Data Analysis

## 📊 Overview

Belajar NumPy dan Pandas menggunakan dataset nyata - data penjualan BMW (2010-2024) dengan 50,000+ records!

**🎯 Focus**: Pure NumPy & Pandas operations - NO visualization libraries

## 📚 Tutorial Structure

### 📓 Core Notebooks

1. **01_data_loading.ipynb** - Load & Explore Data

   - Read CSV with Pandas
   - Explore data structure
   - Basic statistics
   - Check data quality

2. **02_data_cleaning.ipynb** - Clean & Prepare Data

   - Handle missing values
   - Remove duplicates
   - Optimize data types
   - Detect outliers

3. **03_numpy_analysis.ipynb** - NumPy Operations

   - Array conversions & operations
   - Statistical calculations
   - Correlation analysis
   - Advanced NumPy techniques

4. **04_pandas_analysis.ipynb** - Pandas Manipulation
   - Data filtering & selection
   - GroupBy operations
   - Pivot tables
   - Data aggregation

### 📋 Cheat Sheets

- **NUMPY_CHEATSHEET.md** - Complete NumPy reference
- **PANDAS_CHEATSHEET.md** - Complete Pandas reference

## 📊 Dataset: BMW Sales (2010-2024)

**Columns:**

- `Model`: BMW model (3 Series, 5 Series, X5, etc.)
- `Year`: Sales year (2010-2024)
- `Region`: Sales region (Asia, Europe, North America, etc.)
- `Color`: Car color
- `Fuel_Type`: Petrol, Diesel, Electric, Hybrid
- `Transmission`: Automatic or Manual
- `Engine_Size_L`: Engine size in liters
- `Mileage_KM`: Mileage in kilometers
- `Price_USD`: Price in USD
- `Sales_Volume`: Number of units sold
- `Sales_Classification`: High or Low sales

## 🚀 Quick Start

### Installation

```bash
pip install -r requirements.txt
```

### Run Tutorial

```bash
jupyter notebook 01_data_loading.ipynb
```

## 📋 What You'll Learn

### NumPy Skills

✅ Array creation and manipulation
✅ Statistical operations (mean, median, std, etc.)
✅ Correlation and covariance
✅ Vectorized operations
✅ Binning and categorization
✅ Boolean indexing

### Pandas Skills

✅ Reading CSV files
✅ Data exploration and info
✅ Data cleaning techniques
✅ Filtering and selection
✅ GroupBy operations
✅ Pivot tables
✅ Data aggregation
✅ Handling missing data
✅ Data type optimization

## 🎯 Business Questions Answered

Using ONLY NumPy & Pandas, you'll answer:

1. Which BMW model has the highest sales?
2. What's the average price by model and year?
3. How do sales differ by region?
4. What's the correlation between price and mileage?
5. Which fuel type is most popular per region?
6. What's the sales trend over years?
7. Which transmission type dominates?
8. How is engine size related to price?
9. What factors lead to "High" sales classification?
10. What are the statistical profiles of each model?

## �️ Tech Stack

- **Python 3.9+**
- **NumPy 1.24+**: Numerical computing
- **Pandas 2.0+**: Data manipulation
- **Jupyter/JupyterLab 4.0+**: Interactive notebooks

**Note**: No matplotlib, seaborn, or visualization libraries needed!

## 💡 Learning Path

```
Start ➜ 01_data_loading ➜ 02_data_cleaning ➜ 03_numpy_analysis ➜ 04_pandas_analysis
         │                  │                   │                    │
         ▼                  ▼                   ▼                    ▼
    Load CSV          Clean Data        NumPy Stats         Pandas GroupBy
    Explore          Fix Missing       Correlations         Pivot Tables
    Describe         Types             Arrays               Aggregations
```

## � Reference Materials

Check out the **cheat sheets** for quick reference:

- `NUMPY_CHEATSHEET.md` - All NumPy operations
- `PANDAS_CHEATSHEET.md` - All Pandas operations

## 🎓 Who Is This For?

- Data science beginners learning NumPy & Pandas
- Python developers diving into data analysis
- Anyone wanting practical experience with real data
- Students needing NumPy/Pandas practice
- Professionals brushing up on data manipulation skills

---

**🚀 Ready to master NumPy & Pandas? Start with notebook 01!**
