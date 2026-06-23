import os
import re

root_dir = r"c:\xampp\htdocs\Odoo_19\custom_addons"
skip_files = {"logs.md", "modifications_log.md", "replace_icons.py", "replace_binaural.py"}
skip_dirs = {".git", "__pycache__"}

# Valid extensions to modify content
valid_exts = {".py", ".xml", ".csv", ".js", ".po", ".md", ".txt", ".rst"}
valid_files = {"LICENSE"}

def process_content(content):
    # 1. Exact strings from manifest
    content = re.sub(r'["\']author["\']\s*:\s*["\']binaural-dev["\']', '"author": "tecnologiaserviplus"', content, flags=re.IGNORECASE)
    content = re.sub(r'["\']website["\']\s*:\s*["\']https?://(?:www\.)?binauraldev\.com/?["\']', '"website": "https://serviplusve.com/"', content, flags=re.IGNORECASE)
    
    # 2. Exact company names
    content = re.sub(r'Binaural,\s*C\.A\.', 'Multiservicios Serviplus, C.A.', content, flags=re.IGNORECASE)
    content = re.sub(r'Binaural\s*C\.A\.', 'Multiservicios Serviplus, C.A.', content, flags=re.IGNORECASE)
    
    # 3. General replacements (case sensitive)
    # First BINAURAL
    content = content.replace('BINAURAL', 'SERVIPLUS')
    # Then Binaural
    content = content.replace('Binaural', 'Serviplus')
    # Then binaural
    content = content.replace('binaural', 'serviplus')
    
    return content

print("Iniciando reemplazo quirúrgico...")

files_modified = 0
items_renamed = 0

# To rename folders and files safely, we must walk bottom-up
for root, dirs, files in os.walk(root_dir, topdown=False):
    # Process files
    for name in files:
        if name in skip_files:
            continue
            
        file_path = os.path.join(root, name)
        
        # Check if we should process content
        ext = os.path.splitext(name)[1].lower()
        if ext in valid_exts or name in valid_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                new_content = process_content(content)
                
                if content != new_content:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    files_modified += 1
            except Exception as e:
                print(f"Error procesando contenido de {file_path}: {e}")
                
        # Rename file if necessary
        if 'binaural' in name.lower():
            new_name = name.replace('binaural', 'serviplus').replace('Binaural', 'Serviplus').replace('BINAURAL', 'SERVIPLUS')
            new_path = os.path.join(root, new_name)
            try:
                os.rename(file_path, new_path)
                items_renamed += 1
            except Exception as e:
                print(f"Error renombrando {file_path}: {e}")

    # Rename directory if necessary
    dir_name = os.path.basename(root)
    if dir_name in skip_dirs:
        continue
        
    if 'binaural' in dir_name.lower():
        new_dir_name = dir_name.replace('binaural', 'serviplus').replace('Binaural', 'Serviplus').replace('BINAURAL', 'SERVIPLUS')
        new_dir_path = os.path.join(os.path.dirname(root), new_dir_name)
        try:
            os.rename(root, new_dir_path)
            items_renamed += 1
        except Exception as e:
            print(f"Error renombrando {root}: {e}")

print(f"Proceso completado. Archivos modificados: {files_modified}. Archivos/Carpetas renombrados: {items_renamed}.")
