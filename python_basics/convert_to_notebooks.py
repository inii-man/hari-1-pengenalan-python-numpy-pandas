#!/usr/bin/env python3
"""
Script untuk mengonversi examples.py menjadi Jupyter Notebooks
dengan struktur yang lebih baik dan rapi
"""

import json
import re
from pathlib import Path

def create_notebook_from_py(py_file_path):
    """Konversi file Python menjadi Jupyter Notebook"""
    
    with open(py_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    cells = []
    
    # Extract module title from docstring
    title_match = re.search(r'Modul \d+:.*', content)
    if title_match:
        title = title_match.group()
        # Add title cell
        cells.append({
            'cell_type': 'markdown',
            'metadata': {},
            'source': [f'# {title}\n\n', 'Notebook ini berisi contoh-contoh interaktif untuk modul ini.']
        })
    
    # Split content into sections based on major comment blocks
    # Pattern: # 1. SECTION NAME or print("=== SECTION ===")
    lines = content.split('\n')
    
    current_code_block = []
    current_section_title = None
    in_docstring = False
    docstring_char = None
    skip_until_section = True
    
    for i, line in enumerate(lines):
        # Skip initial docstring
        if i < 20 and ('"""' in line or "'''" in line):
            if not in_docstring:
                in_docstring = True
                docstring_char = '"""' if '"""' in line else "'''"
            elif docstring_char in line:
                in_docstring = False
                skip_until_section = True
            continue
        
        if in_docstring:
            continue
        
        # Check for section header (e.g., # 1. BASIC IF STATEMENT)
        if re.match(r'^# \d+\.', line):
            # Save previous section if exists
            if current_code_block and not skip_until_section:
                if current_section_title:
                    cells.append({
                        'cell_type': 'markdown',
                        'metadata': {},
                        'source': [f'## {current_section_title}']
                    })
                
                # Clean up code block
                code_lines = '\n'.join(current_code_block).strip()
                if code_lines:
                    cells.append({
                        'cell_type': 'code',
                        'execution_count': None,
                        'metadata': {},
                        'outputs': [],
                        'source': [code_lines]
                    })
                
                current_code_block = []
            
            # Extract section title
            current_section_title = line[2:].strip()
            skip_until_section = False
            
        elif not skip_until_section and line.strip():
            # Add line to current code block (skip only section header comments)
            if not re.match(r'^# \d+\.', line):
                # Skip the print line with section header
                if not (line.strip().startswith('print(') and ('===' in line or current_section_title.upper() in line.upper())):
                    current_code_block.append(line)
    
    # Add last section
    if current_code_block and not skip_until_section:
        if current_section_title:
            cells.append({
                'cell_type': 'markdown',
                'metadata': {},
                'source': [f'## {current_section_title}']
            })
        
        code_lines = '\n'.join(current_code_block).strip()
        if code_lines:
            cells.append({
                'cell_type': 'code',
                'execution_count': None,
                'metadata': {},
                'outputs': [],
                'source': [code_lines]
            })
    
    # Create notebook structure
    notebook = {
        'cells': cells,
        'metadata': {
            'kernelspec': {
                'display_name': 'Python 3',
                'language': 'python',
                'name': 'python3'
            },
            'language_info': {
                'codemirror_mode': {
                    'name': 'ipython',
                    'version': 3
                },
                'file_extension': '.py',
                'mimetype': 'text/x-python',
                'name': 'python',
                'nbconvert_exporter': 'python',
                'pygments_lexer': 'ipython3',
                'version': '3.9.0'
            }
        },
        'nbformat': 4,
        'nbformat_minor': 4
    }
    
    return notebook

def main():
    """Main function to convert all examples.py to notebooks"""
    
    # List of modules to convert (skip 01 as it's already done manually)
    modules = [
        '02_variables_datatypes',
        '03_operators',
        '04_control_structures',
        '05_loops',
        '06_functions',
        '07_data_structures',
        '08_file_handling',
        '09_error_handling',
        '10_modules_packages'
    ]
    
    print("🔄 Converting Python files to Jupyter Notebooks...\n")
    
    converted_count = 0
    failed = []
    
    for module in modules:
        py_file = Path(module) / 'examples.py'
        ipynb_file = Path(module) / 'examples.ipynb'
        
        if not py_file.exists():
            print(f"❌ {module}: File not found")
            failed.append(module)
            continue
        
        try:
            notebook = create_notebook_from_py(py_file)
            
            # Write notebook to file
            with open(ipynb_file, 'w', encoding='utf-8') as f:
                json.dump(notebook, f, indent=2, ensure_ascii=False)
            
            print(f"✅ {module}/examples.ipynb created ({len(notebook['cells'])} cells)")
            converted_count += 1
            
        except Exception as e:
            print(f"❌ {module}: {str(e)}")
            failed.append(module)
    
    print(f"\n{'='*50}")
    print(f"✨ Conversion complete!")
    print(f"   Converted: {converted_count}/{len(modules)} modules")
    
    if failed:
        print(f"   Failed: {', '.join(failed)}")
    else:
        print(f"   All modules converted successfully! 🎉")
    print(f"{'='*50}")

if __name__ == '__main__':
    main()
