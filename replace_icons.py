import os
import shutil

# Ruta de la carpeta raíz (donde se ejecuta el script)
root_dir = os.path.dirname(os.path.abspath(__file__))

# Ruta del logo maestro
master_icon = os.path.join(root_dir, 'icon.png')

if not os.path.exists(master_icon):
    print(f"Error: No se encontró el logo maestro en {master_icon}")
    exit(1)

# Buscar en todos los subdirectorios
for item in os.listdir(root_dir):
    item_path = os.path.join(root_dir, item)
    
    # Solo procesar si es un directorio y no empieza con punto (oculto)
    if os.path.isdir(item_path) and not item.startswith('.'):
        # En Odoo, los íconos suelen estar en static/description/icon.png
        # pero el script buscará cualquier icon.png recursivamente dentro del módulo
        for root, dirs, files in os.walk(item_path):
            if 'icon.png' in files:
                target_icon = os.path.join(root, 'icon.png')
                try:
                    shutil.copy2(master_icon, target_icon)
                    print(f"Reemplazado: {target_icon}")
                except Exception as e:
                    print(f"Error al reemplazar {target_icon}: {e}")

print("Proceso completado.")
