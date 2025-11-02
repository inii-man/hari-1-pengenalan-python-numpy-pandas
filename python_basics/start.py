#!/usr/bin/env python3
"""
🐍 Python Basics - Startup Script
==================================

Script untuk memulai pembelajaran Python Basics.
Jalankan script ini untuk mendapatkan panduan memulai.
"""

import os
import sys
from pathlib import Path

def print_banner():
    """Menampilkan banner welcome"""
    banner = """
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║              🐍 PYTHON BASICS LEARNING MODULES              ║
║                                                              ║
║              Selamat datang di kursus Python!               ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def check_python_version():
    """Mengecek versi Python"""
    version = sys.version_info
    print(f"🔍 Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 6:
        print("✅ Python version compatible!")
        return True
    else:
        print("❌ Python 3.6+ required!")
        return False

def list_modules():
    """Menampilkan daftar modul yang tersedia"""
    modules = [
        ("01_introduction", "Pengenalan Python dan setup environment"),
        ("02_variables_datatypes", "Variables dan tipe data dasar"),
        ("03_operators", "Operator aritmatika, perbandingan, dan logika"),
        ("04_control_structures", "If, elif, else statements"),
        ("05_loops", "For loop, while loop, dan kontrol perulangan"),
        ("06_functions", "Membuat dan menggunakan functions"),
        ("07_data_structures", "Lists, tuples, dictionaries, sets"),
        ("08_file_handling", "Membaca dan menulis file"),
        ("09_error_handling", "Try-except dan exception handling"),
        ("10_modules_packages", "Import modules dan packages")
    ]
    
    print("\n📚 DAFTAR MODUL PEMBELAJARAN:")
    print("=" * 60)
    
    for i, (folder, description) in enumerate(modules, 1):
        status = "✅" if Path(folder).exists() else "❌"
        print(f"{status} {i:2d}. {description}")
    
    print("=" * 60)

def show_quick_start():
    """Menampilkan panduan quick start"""
    print("\n🚀 PANDUAN MEMULAI:")
    print("1. Mulai dari Modul 1: cd 01_introduction")
    print("2. Baca README.md di setiap folder")
    print("3. Jalankan examples.py: python examples.py")
    print("4. Kerjakan exercises.py")
    print("5. Cek jawaban di solutions.py")
    print("6. Lanjut ke modul berikutnya")

def show_useful_commands():
    """Menampilkan command yang berguna"""
    print("\n💡 COMMANDS BERGUNA:")
    print("• python examples.py          - Jalankan contoh kode")
    print("• python exercises.py         - Jalankan latihan")
    print("• python solutions.py         - Lihat solusi")
    print("• python -i filename.py       - Interactive mode")
    print("• python -c 'print(\"hello\")'  - One-liner")

def show_resources():
    """Menampilkan sumber belajar tambahan"""
    print("\n📖 SUMBER BELAJAR TAMBAHAN:")
    print("• README.md          - Panduan utama")
    print("• PROGRESS.md        - Track progress belajar")
    print("• CHEAT_SHEET.md     - Quick reference")
    print("• Python.org         - Dokumentasi resmi")
    print("• Real Python        - Tutorial advanced")

def interactive_menu():
    """Menu interaktif untuk navigasi"""
    while True:
        print("\n" + "="*50)
        print("📋 MENU NAVIGASI:")
        print("1. Lihat daftar modul")
        print("2. Panduan memulai")
        print("3. Commands berguna")
        print("4. Sumber belajar")
        print("5. Keluar")
        print("="*50)
        
        try:
            choice = input("Pilih menu (1-5): ").strip()
            
            if choice == '1':
                list_modules()
            elif choice == '2':
                show_quick_start()
            elif choice == '3':
                show_useful_commands()
            elif choice == '4':
                show_resources()
            elif choice == '5':
                print("\n🎉 Selamat belajar Python!")
                print("Happy Coding! 🐍✨")
                break
            else:
                print("❌ Pilihan tidak valid!")
                
        except KeyboardInterrupt:
            print("\n\n👋 Sampai jumpa!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

def main():
    """Fungsi utama"""
    print_banner()
    
    if not check_python_version():
        return
    
    print("\n🎯 LEARNING OBJECTIVES:")
    print("Setelah menyelesaikan semua modul, Anda akan dapat:")
    print("• Menulis program Python dasar")
    print("• Memahami konsep programming fundamental")
    print("• Melanjutkan ke topik advanced Python")
    
    # Auto-show modules if running directly
    list_modules()
    show_quick_start()
    
    # Ask if user wants interactive menu
    print("\n" + "?"*50)
    try:
        response = input("Apakah Anda ingin masuk ke menu interaktif? (y/n): ").lower()
        if response in ['y', 'yes', 'ya']:
            interactive_menu()
        else:
            print("\n🎉 Selamat belajar!")
            print("💡 Tip: Jalankan 'python start.py' kapan saja untuk bantuan")
            
    except KeyboardInterrupt:
        print("\n\n👋 Sampai jumpa!")

if __name__ == "__main__":
    main()