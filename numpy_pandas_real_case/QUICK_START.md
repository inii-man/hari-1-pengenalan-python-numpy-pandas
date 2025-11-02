# 🚀 Quick Start Guide - NumPy & Pandas Tutorial

## 📁 What's Included

```
numpy_pandas_real_case/
├── bmw_sales_data.csv              # BMW sales dataset (50,000+ records)
├── README.md                       # Tutorial overview
├── QUICK_START.md                  # This file
├── NUMPY_CHEATSHEET.md             # Complete NumPy reference
├── PANDAS_CHEATSHEET.md            # Complete Pandas reference
├── requirements.txt                # Python dependencies
├── 01_data_loading.ipynb           # Load & explore data
├── 02_data_cleaning.ipynb          # Clean & prepare data
├── 03_numpy_analysis.ipynb         # NumPy operations
└── 04_pandas_analysis.ipynb        # Pandas manipulation
```

**Note**: This tutorial focuses ONLY on NumPy and Pandas - no visualization libraries!

## ⚡ Quick Start (3 Steps)

### Step 1: Install Requirements

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install numpy pandas jupyter
```

### Step 2: Navigate to Folder

```bash
cd /Users/sulaimansaleh/Documents/py/1/numpy_pandas_real_case
```

### Step 3: Start Jupyter

```bash
jupyter lab
# atau
jupyter notebook
```

## 📚 Tutorial Sequence

### 01. Data Loading & Exploration (Start Here!)

**Time:** 15-20 minutes  
**What you'll learn:**

- Load CSV with Pandas
- Explore data structure (`df.info()`, `df.describe()`)
- Check data quality
- Understand the dataset

**Key operations:** `pd.read_csv()`, `.head()`, `.tail()`, `.info()`, `.describe()`

---

### 02. Data Cleaning & Preparation

**Time:** 20-25 minutes  
**What you'll learn:**

- Handle missing values (`.fillna()`, `.dropna()`)
- Remove duplicates (`.drop_duplicates()`)
- Optimize data types (`.astype()`)
- Detect outliers using NumPy/Pandas

**Key operations:** `.isnull()`, `.fillna()`, `.drop_duplicates()`, `.astype()`

---

### 03. NumPy Analysis

**Time:** 25-30 minutes  
**What you'll learn:**

- Convert Pandas to NumPy arrays (`.values`, `.to_numpy()`)
- Array operations (`np.mean()`, `np.std()`, `np.median()`)
- Statistical calculations
- Correlation analysis (`np.corrcoef()`)
- Boolean indexing

**Key operations:** `np.array()`, `np.mean()`, `np.corrcoef()`, array slicing

---

### 04. Pandas Manipulation

**Time:** 20-25 minutes  
**What you'll learn:**

- Group by operations (`.groupby()`)
- Pivot tables (`.pivot_table()`)
- Data aggregation (`.agg()`)
- Filtering & selection (`.loc[]`, `.iloc[]`)
- Advanced queries

**Key operations:** `.groupby()`, `.pivot_table()`, `.agg()`, `.loc[]`, `.query()`

---

## 🎯 Learning Path

### 🟢 Beginner Track (1.5-2 hours)

Follow notebooks **01 → 02**

- Focus on loading and cleaning data
- Learn basic Pandas operations
- Get comfortable with DataFrames

### 🟡 Intermediate Track (2.5-3 hours)

Follow notebooks **01 → 02 → 03**

- Add NumPy operations to your toolkit
- Learn array manipulation
- Statistical analysis with NumPy

### 🔴 Advanced Track (3-4 hours)

Complete **ALL notebooks 01 → 02 → 03 → 04**

- Master both NumPy and Pandas
- Complete data analysis pipeline
- Real-world problem solving
- Reference cheat sheets for quick lookup

---

## 💡 Pro Tips

### Run Cells

- **Shift + Enter**: Run cell and move to next
- **Ctrl + Enter**: Run cell and stay
- **Alt + Enter**: Run cell and insert new cell below

### Save Work

- **Ctrl + S**: Save notebook
- Auto-save is enabled by default

### Restart Kernel

If something goes wrong:

- **Kernel → Restart**: Fresh start
- **Kernel → Restart & Run All**: Rerun everything

### Explore Data

Feel free to:

- ✅ Modify code cells
- ✅ Add new cells
- ✅ Try different analyses
- ✅ Create new visualizations

### Get Help

In code cells:

```python
# Show documentation
help(pd.read_csv)

# Quick help
pd.read_csv?

# Detailed help
pd.read_csv??
```

---

## 🎨 Customization Ideas

After completing the tutorials, try:

1. **Different Filters**

   - Analyze specific years: `df[df['Year'] >= 2020]`
   - Focus on particular regions: `df[df['Region'] == 'Europe']`
   - Compare fuel types: `df.groupby('Fuel_Type').agg(...)`

2. **Statistical Analysis**

   - Correlation matrices: `df.corr()`
   - Percentile analysis: `df.quantile([0.25, 0.5, 0.75])`
   - Distribution analysis: `df['Price_USD'].describe()`

3. **Advanced NumPy Operations**

   - Custom binning: `np.digitize()`
   - Array broadcasting
   - Matrix operations
   - Rolling calculations

4. **Export Results**
   - Save to CSV: `df.to_csv('results.csv')`
   - Export to Excel: `df.to_excel('analysis.xlsx')`
   - Create summary tables

---

## 📊 Dataset Overview

**BMW Sales Data (2010-2024)**

| Column               | Description           | Type        |
| -------------------- | --------------------- | ----------- |
| Model                | BMW model name        | Categorical |
| Year                 | Sales year            | Numeric     |
| Region               | Geographic region     | Categorical |
| Color                | Car color             | Categorical |
| Fuel_Type            | Type of fuel          | Categorical |
| Transmission         | Transmission type     | Categorical |
| Engine_Size_L        | Engine size in liters | Numeric     |
| Mileage_KM           | Distance traveled     | Numeric     |
| Price_USD            | Price in USD          | Numeric     |
| Sales_Volume         | Number of units sold  | Numeric     |
| Sales_Classification | High/Low sales        | Categorical |

**Stats:**

- 📊 50,000+ records
- 🗓️ 15 years of data (2010-2024)
- 🌍 6 regions
- 🚗 9 BMW models
- 💰 Price range: $30k - $120k

---

## 🔥 Quick Commands

```bash
# Navigate to folder
cd numpy_pandas_real_case

# Install packages
pip install -r requirements.txt

# Or install manually
pip install numpy pandas jupyter

# Start Jupyter Lab
jupyter lab

# Start Jupyter Notebook
jupyter notebook

# Run specific notebook from terminal
jupyter nbconvert --execute --to html 01_data_loading.ipynb

# Convert notebook to Python script
jupyter nbconvert --to python 01_data_loading.ipynb

# Check installed packages
pip list | grep -E "numpy|pandas|jupyter"

# Check versions
python -c "import numpy; print('NumPy:', numpy.__version__)"
python -c "import pandas; print('Pandas:', pandas.__version__)"
```

---

## ✅ Checklist

Track your progress:

- [ ] Installed NumPy, Pandas, Jupyter
- [ ] Opened first notebook successfully
- [ ] Completed notebook 01: Data Loading
- [ ] Completed notebook 02: Data Cleaning
- [ ] Completed notebook 03: NumPy Analysis
- [ ] Completed notebook 04: Pandas Manipulation
- [ ] Reviewed NumPy cheat sheet
- [ ] Reviewed Pandas cheat sheet
- [ ] Tried custom NumPy operations
- [ ] Tried custom Pandas queries

---

## 🆘 Troubleshooting

### Jupyter won't start?

```bash
pip install --upgrade jupyter jupyterlab
```

### Module not found?

```bash
pip install numpy pandas jupyter
```

### Kernel keeps dying?

- Restart kernel: Kernel → Restart
- Check Python version: `python --version`
- Reinstall packages

### CSV file not found?

- Check you're in the correct directory
- File should be: `bmw_sales_data.csv`
- Use absolute path if needed

---

## 🎓 Learning Resources

### Official Documentation

- [NumPy Docs](https://numpy.org/doc/)
- [Pandas Docs](https://pandas.pydata.org/docs/)
- [NumPy User Guide](https://numpy.org/doc/stable/user/)
- [Pandas User Guide](https://pandas.pydata.org/docs/user_guide/index.html)

### Next Steps

After completing this tutorial:

1. Try kaggle.com for more datasets
2. Take DataCamp or Coursera courses
3. Work on personal projects
4. Join data science communities

---

## 🌟 Ready to Start?

Open your terminal and run:

```bash
cd numpy_pandas_real_case
jupyter lab
```

Then open `01_data_loading.ipynb` and start learning! 🚀

**Don't forget to check the cheat sheets!**

- `NUMPY_CHEATSHEET.md` - Your NumPy quick reference
- `PANDAS_CHEATSHEET.md` - Your Pandas quick reference

---

**Questions? Issues? Feedback?**  
Remember: The best way to learn is by doing. Don't just read the code - run it, modify it, break it, fix it! 💪

**Focus**: This tutorial is about mastering NumPy & Pandas - no distractions from visualization libraries!

**Happy Learning!** 🎉
