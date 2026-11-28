{
    "name": "Venezuela - Inventario/Compras",
    "version": "20.0.1.1.0",
    "license": "LGPL-3",
    "summary": "Módulo para gestionar inventario/compras en Venezuela",
    "description": """
        Este módulo personaliza el proceso de gestión de inventario/compras para cumplir con las regulaciones venezolanas.
    """,
    "author": "tecnologiaserviplus",
    "website": "https://serviplusve.com/",
    "category": "Purchase",
    "depends": [
        "purchase_stock",
    ],
    "data": [
        "security/ir.access.csv",
    ],
    "application": True,
    "images": ["static/description/icon.png"],
}
