# 🚀 Quick Start Guide - Python Basics Notebooks

## �� Notebooks Tersedia

Semua modul sekarang tersedia dalam format Jupyter Notebook (.ipynb):

```
python_basics/
├── 01_introduction/examples.ipynb          ⭐ Mulai di sini!
├── 02_variables_datatypes/examples.ipynb
├── 03_operators/examples.ipynb
├── 04_control_structures/examples.ipynb
├── 05_loops/examples.ipynb
├── 06_functions/examples.ipynb
├── 07_data_structures/examples.ipynb
├── 08_file_handling/examples.ipynb
├── 09_error_handling/examples.ipynb
└── 10_modules_packages/examples.ipynb
```

## 🎯 3 Cara Membuka Notebooks

### Option 1: Jupyter Lab (Recommended) 💎

```bash
# Install Jupyter Lab
pip install jupyterlab

# Jalankan dari folder python_basics
cd /Users/sulaimansaleh/Documents/py/1/python_basics
jupyter lab

# Browser akan terbuka otomatis di http://localhost:8888
```

**Advantages:**
- Interface modern dan powerful
- Bisa buka multiple notebooks sekaligus
- File browser terintegrasi
- Fitur lengkap

### Option 2: VS Code (Easiest) ⚡

1. Buka VS Code
2. Install extension "Jupyter" (Microsoft)
3. Open folder `python_basics`
4. Klik file `.ipynb` untuk membuka
5. Jalankan cell dengan `Shift+Enter` atau tombol ▶️

**Advantages:**
- Sudah ada di VS Code
- Tidak perlu terminal tambahan
- Intellisense & autocomplete
- Git integration

### Option 3: Google Colab (Online) ☁️

1. Upload file `.ipynb` ke Google Drive
2. Klik kanan → Open with → Google Colaboratory
3. Jalankan cells secara online

**Advantages:**
- Tidak perlu install apapun
- Gratis GPU/TPU access
- Bisa akses dari mana saja
- Auto-save ke Drive

## ⌨️ Keyboard Shortcuts

### Mode Command (tekan Esc)
- `A` - Insert cell above
- `B` - Insert cell below
- `D, D` - Delete cell
- `M` - Change to markdown
- `Y` - Change to code
- `Shift+Enter` - Run cell and select next
- `Ctrl+Enter` - Run cell

### Mode Edit (tekan Enter)
- `Shift+Enter` - Run cell
- `Tab` - Autocomplete
- `Shift+Tab` - Show documentation

## 📚 Learning Path

### 🟢 Beginner (Start Here)
1. **01_introduction** - Hello World, basics
2. **02_variables_datatypes** - Variables, strings, numbers
3. **03_operators** - Math, comparison, logic
4. **04_control_structures** - If/else statements

### 🟡 Intermediate
5. **05_loops** - For, while, comprehensions
6. **06_functions** - Define, parameters, lambda
7. **07_data_structures** - Lists, dicts, sets

### 🔴 Advanced
8. **08_file_handling** - Read/write files, CSV, JSON
9. **09_error_handling** - Try/except, custom exceptions
10. **10_modules_packages** - Import, create packages

## 💡 Tips

### Jalankan Cell
- Klik cell → tekan `Shift+Enter`
- Atau klik tombol ▶️ Run

### Ubah Code
- Klik di dalam cell
- Edit sesuka hati
- Jalankan ulang untuk melihat hasil

### Reset Kernel
Jika code error atau stuck:
- Jupyter: Kernel → Restart
- VS Code: Klik "Restart" di toolbar

### Save Work
- Jupyter: `Ctrl+S` atau File → Save
- VS Code: `Ctrl+S` (auto-save)

## 🎨 Cell Types

### Code Cell
```python
# Jalankan kode Python
print("Hello World")
x = 10
print(x * 2)
```

### Markdown Cell
```markdown
# Heading
**Bold** *Italic*
- List item
```

## 🔥 Quick Examples

### Membuka Modul Tertentu

```bash
# Langsung buka modul loops
cd python_basics/05_loops
jupyter notebook examples.ipynb
```

### Menjalankan Semua Cells

Di Jupyter/VS Code:
- Cell → Run All
- Atau toolbar → ▶️▶️ Run All

### Export ke Python

```bash
# Convert notebook ke .py file
jupyter nbconvert --to python examples.ipynb
```

### Export ke HTML

```bash
# Convert notebook ke HTML
jupyter nbconvert --to html examples.ipynb
```

## 📊 Progress Tracker

Tandai setelah selesai belajar:

- [ ] Module 1: Introduction
- [ ] Module 2: Variables & Data Types
- [ ] Module 3: Operators
- [ ] Module 4: Control Structures
- [ ] Module 5: Loops
- [ ] Module 6: Functions
- [ ] Module 7: Data Structures
- [ ] Module 8: File Handling
- [ ] Module 9: Error Handling
- [ ] Module 10: Modules & Packages

## 🆘 Troubleshooting

### Jupyter tidak bisa dibuka?
```bash
# Install ulang
pip install --upgrade jupyterlab

# Atau gunakan conda
conda install -c conda-forge jupyterlab
```

### Kernel error di VS Code?
- Klik "Select Kernel" di kanan atas
- Pilih Python environment yang benar

### Import error?
```bash
# Install module yang kurang
pip install numpy pandas matplotlib
```

## 🎯 Next Steps

1. ✅ Buka `01_introduction/examples.ipynb`
2. 🔄 Jalankan setiap cell satu per satu
3. 💡 Eksperimen dengan mengubah code
4. 📝 Buat catatan di markdown cells
5. 🚀 Lanjut ke modul berikutnya

## 🌟 Pro Tips

1. **Eksperimen**: Ubah angka, string, variables
2. **Print Everything**: Tambah `print()` untuk debug
3. **Break Things**: Belajar dari error
4. **Save Often**: `Ctrl+S` adalah teman Anda
5. **Take Notes**: Tambah markdown cells untuk catatan

---

📚 **Ready to start?**

```bash
cd /Users/sulaimansaleh/Documents/py/1/python_basics
jupyter lab
# Buka 01_introduction/examples.ipynb
```

🎉 **Happy Learning!**
