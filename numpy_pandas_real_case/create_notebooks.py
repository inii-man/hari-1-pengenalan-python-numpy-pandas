#!/usr/bin/env python3
"""Generate all tutorial notebooks for BMW Sales Analysis"""

import json

notebooks = {
    "02_data_cleaning.ipynb": {
        "title": "02. Data Cleaning & Preparation",
        "objectives": [
            "Handle missing values",
            "Remove duplicates",
            "Convert data types",
            "Detect and handle outliers",
            "Create clean dataset"
        ],
        "sections": [
            ("Import Libraries & Load Data", """import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Load data
df = pd.read_csv('bmw_sales_data.csv')
print(f"✅ Data loaded: {df.shape}")
print(f"📊 Rows: {df.shape[0]:,}, Columns: {df.shape[1]}")"""),
            
            ("Check Data Quality", """# Check for missing values
print("🔍 Missing Values:")
print(df.isnull().sum())

# Check for duplicates
duplicates = df.duplicated().sum()
print(f"\\n🔍 Duplicate rows: {duplicates}")

# Data types
print("\\n📊 Data Types:")
print(df.dtypes)"""),
            
            ("Handle Missing Values", """# If missing values exist, handle them
if df.isnull().sum().sum() > 0:
    print("⚠️ Handling missing values...")
    
    # For numeric columns: fill with median
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        if df[col].isnull().sum() > 0:
            df[col].fillna(df[col].median(), inplace=True)
            print(f"  Filled {col} with median")
    
    # For categorical columns: fill with mode
    cat_cols = df.select_dtypes(include=['object']).columns
    for col in cat_cols:
        if df[col].isnull().sum() > 0:
            df[col].fillna(df[col].mode()[0], inplace=True)
            print(f"  Filled {col} with mode")
    
    print("\\n✅ Missing values handled")
else:
    print("✅ No missing values found!")"""),
            
            ("Remove Duplicates", """# Remove duplicates if any
if duplicates > 0:
    print(f"🗑️ Removing {duplicates} duplicate rows...")
    df_clean = df.drop_duplicates()
    print(f"✅ Clean dataset: {df_clean.shape}")
else:
    df_clean = df.copy()
    print("✅ No duplicates found!")

print(f"\\nFinal shape: {df_clean.shape}")"""),
            
            ("Data Type Optimization", """# Optimize data types for memory efficiency
print("💾 Optimizing data types...")

# Convert Year to int
df_clean['Year'] = df_clean['Year'].astype('int16')

# Convert categorical to category dtype
cat_columns = ['Model', 'Region', 'Color', 'Fuel_Type', 'Transmission', 'Sales_Classification']
for col in cat_columns:
    df_clean[col] = df_clean[col].astype('category')

# Optimize numeric columns
df_clean['Engine_Size_L'] = df_clean['Engine_Size_L'].astype('float32')
df_clean['Mileage_KM'] = df_clean['Mileage_KM'].astype('int32')
df_clean['Price_USD'] = df_clean['Price_USD'].astype('int32')
df_clean['Sales_Volume'] = df_clean['Sales_Volume'].astype('int32')

print("\\n✅ Data types optimized!")
print(f"\\nMemory usage before: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
print(f"Memory usage after: {df_clean.memory_usage(deep=True).sum() / 1024**2:.2f} MB")"""),
            
            ("Outlier Detection", """# Detect outliers using IQR method
print("�� Detecting outliers...\\n")

numeric_cols = ['Engine_Size_L', 'Mileage_KM', 'Price_USD', 'Sales_Volume']

for col in numeric_cols:
    Q1 = df_clean[col].quantile(0.25)
    Q3 = df_clean[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = df_clean[(df_clean[col] < lower_bound) | (df_clean[col] > upper_bound)]
    
    print(f"{col:20s}: {len(outliers):5,} outliers ({len(outliers)/len(df_clean)*100:.2f}%)")
    print(f"  Range: [{lower_bound:.2f}, {upper_bound:.2f}]")
    print(f"  Actual: [{df_clean[col].min():.2f}, {df_clean[col].max():.2f}]\\n")"""),
            
            ("Save Clean Data", """# Save clean dataset
df_clean.to_csv('bmw_sales_clean.csv', index=False)
print("✅ Clean dataset saved as 'bmw_sales_clean.csv'")

# Summary
print("\\n📊 Cleaning Summary:")
print(f"  Original rows: {df.shape[0]:,}")
print(f"  Clean rows: {df_clean.shape[0]:,}")
print(f"  Rows removed: {df.shape[0] - df_clean.shape[0]:,}")
print(f"  Memory saved: {(df.memory_usage(deep=True).sum() - df_clean.memory_usage(deep=True).sum()) / 1024**2:.2f} MB")""")
        ]
    },
    
    "03_numpy_analysis.ipynb": {
        "title": "03. NumPy Operations & Analysis",
        "objectives": [
            "Convert Pandas to NumPy arrays",
            "Perform array operations",
            "Calculate statistics with NumPy",
            "Vectorized operations",
            "Matrix operations"
        ],
        "sections": [
            ("Import Libraries & Load Data", """import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load clean data
df = pd.read_csv('bmw_sales_clean.csv')
print(f"✅ Data loaded: {df.shape}")"""),
            
            ("Convert to NumPy Arrays", """# Convert numeric columns to NumPy arrays
years = df['Year'].values
engine_size = df['Engine_Size_L'].values
mileage = df['Mileage_KM'].values
price = df['Price_USD'].values
sales_volume = df['Sales_Volume'].values

print("🔢 NumPy Arrays Created:")
print(f"  Years shape: {years.shape}")
print(f"  Engine size shape: {engine_size.shape}")
print(f"  Mileage shape: {mileage.shape}")
print(f"  Price shape: {price.shape}")
print(f"  Sales volume shape: {sales_volume.shape}")

# Create 2D array with all numeric columns
numeric_data = np.column_stack([years, engine_size, mileage, price, sales_volume])
print(f"\\n📊 Combined array shape: {numeric_data.shape}")"""),
            
            ("Basic NumPy Statistics", """print("📈 Statistical Analysis with NumPy:\\n")

# Price statistics
print("Price (USD):")
print(f"  Mean: ${np.mean(price):,.2f}")
print(f"  Median: ${np.median(price):,.2f}")
print(f"  Std Dev: ${np.std(price):,.2f}")
print(f"  Min: ${np.min(price):,.2f}")
print(f"  Max: ${np.max(price):,.2f}")
print(f"  25th percentile: ${np.percentile(price, 25):,.2f}")
print(f"  75th percentile: ${np.percentile(price, 75):,.2f}")

# Mileage statistics
print("\\nMileage (KM):")
print(f"  Mean: {np.mean(mileage):,.2f} km")
print(f"  Median: {np.median(mileage):,.2f} km")
print(f"  Std Dev: {np.std(mileage):,.2f} km")
print(f"  Min: {np.min(mileage):,.2f} km")
print(f"  Max: {np.max(mileage):,.2f} km")"""),
            
            ("Array Operations", """print("🔢 NumPy Array Operations:\\n")

# Calculate price per kilometer
price_per_km = price / mileage
print(f"Average price per km: ${np.mean(price_per_km):.2f}")
print(f"Median price per km: ${np.median(price_per_km):.2f}")

# Calculate depreciation (assuming new price is max price)
max_price = np.max(price)
depreciation = (max_price - price) / max_price * 100
print(f"\\nAverage depreciation: {np.mean(depreciation):.2f}%")

# Find cars with above average price
above_avg_price = price > np.mean(price)
print(f"\\nCars above average price: {np.sum(above_avg_price):,} ({np.sum(above_avg_price)/len(price)*100:.2f}%)")

# Find high mileage cars (>100k km)
high_mileage = mileage > 100000
print(f"High mileage cars (>100k km): {np.sum(high_mileage):,} ({np.sum(high_mileage)/len(mileage)*100:.2f}%)")"""),
            
            ("Correlation Analysis", """print("📊 Correlation Analysis:\\n")

# Calculate correlation between price and mileage
corr_price_mileage = np.corrcoef(price, mileage)[0, 1]
print(f"Price vs Mileage correlation: {corr_price_mileage:.4f}")

# Calculate correlation between price and engine size
corr_price_engine = np.corrcoef(price, engine_size)[0, 1]
print(f"Price vs Engine Size correlation: {corr_price_engine:.4f}")

# Calculate correlation between mileage and year
corr_mileage_year = np.corrcoef(mileage, years)[0, 1]
print(f"Mileage vs Year correlation: {corr_mileage_year:.4f}")

# Correlation matrix for all numeric columns
corr_matrix = np.corrcoef(numeric_data.T)
print(f"\\nCorrelation Matrix shape: {corr_matrix.shape}")
print("\\nCorrelation Matrix:")
labels = ['Year', 'Engine', 'Mileage', 'Price', 'Sales']
for i, label in enumerate(labels):
    print(f"{label:8s}:", end='')
    for j in range(len(labels)):
        print(f"{corr_matrix[i,j]:7.3f}", end='')
    print()"""),
            
            ("Binning and Categorization", """print("📦 Data Binning with NumPy:\\n")

# Bin prices into categories
price_bins = np.array([0, 50000, 75000, 100000, 150000])
price_categories = np.digitize(price, price_bins)
print("Price Categories:")
for i in range(1, len(price_bins)):
    count = np.sum(price_categories == i)
    print(f"  ${price_bins[i-1]:,} - ${price_bins[i]:,}: {count:,} cars ({count/len(price)*100:.1f}%)")
count = np.sum(price_categories == len(price_bins))
print(f"  Above ${price_bins[-1]:,}: {count:,} cars ({count/len(price)*100:.1f}%)")

# Bin years into periods
year_bins = np.array([2009, 2014, 2019, 2025])
year_categories = np.digitize(years, year_bins)
print("\\nYear Periods:")
periods = ['2010-2014', '2015-2019', '2020-2024']
for i in range(1, len(year_bins)):
    count = np.sum(year_categories == i)
    print(f"  {periods[i-1]}: {count:,} cars ({count/len(years)*100:.1f}%)")"""),
            
            ("Advanced NumPy Operations", """print("🎯 Advanced NumPy Operations:\\n")

# Calculate moving average of prices (window=100)
window = 100
price_sorted = np.sort(price)
moving_avg = np.convolve(price_sorted, np.ones(window)/window, mode='valid')
print(f"Moving average (window={window}): ${np.mean(moving_avg):,.2f}")

# Find percentiles
percentiles = [10, 25, 50, 75, 90, 95, 99]
print("\\nPrice Percentiles:")
for p in percentiles:
    value = np.percentile(price, p)
    print(f"  {p}th percentile: ${value:,.2f}")

# Calculate z-scores for prices
z_scores = (price - np.mean(price)) / np.std(price)
print(f"\\nZ-scores: {len(z_scores)} calculated")
print(f"  Extreme values (|z| > 3): {np.sum(np.abs(z_scores) > 3):,}")
print(f"  Outliers (|z| > 2): {np.sum(np.abs(z_scores) > 2):,}")

# Standardize all numeric features
numeric_standardized = (numeric_data - np.mean(numeric_data, axis=0)) / np.std(numeric_data, axis=0)
print(f"\\nStandardized data shape: {numeric_standardized.shape}")
print(f"Standardized means (should be ~0): {np.mean(numeric_standardized, axis=0)}")
print(f"Standardized stds (should be ~1): {np.std(numeric_standardized, axis=0)}")""")
        ]
    }
}

def create_notebook(title, objectives, sections):
    """Create a Jupyter notebook"""
    cells = []
    
    # Title cell
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [f"# {title}\\n\\n## 🎯 Learning Objectives\\n" + "\\n".join([f"- {obj}" for obj in objectives])]
    })
    
    # Create cells for each section
    for i, (section_title, code) in enumerate(sections, 1):
        # Section header
        cells.append({
            "cell_type": "markdown",
            "metadata": {},
            "source": [f"## {i}. {section_title}"]
        })
        
        # Code cell
        cells.append({
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [code]
        })
    
    # Create notebook structure
    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {"name": "ipython", "version": 3},
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.9.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    return notebook

# Generate notebooks
print("📓 Generating tutorial notebooks...\\n")
for filename, content in notebooks.items():
    notebook = create_notebook(content["title"], content["objectives"], content["sections"])
    with open(filename, 'w') as f:
        json.dump(notebook, f, indent=2)
    print(f"✅ Created: {filename}")

print("\\n✨ All notebooks generated successfully!")
