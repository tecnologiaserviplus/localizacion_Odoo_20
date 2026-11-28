{
    "name": "Venezuela - Libro de Inventario",
    "summary": """
        Módulo de libro de Inventario Venezuela
    """,
    "license": "LGPL-3",
    "author": "Serviplusdev",
    "website": "https://serviplusve.com/",
    "category": "Stock / Inventory",
    "version": "20.0.1.0.0",
    "depends": ["stock", "account","sale_stock"],
    "data": [
        "security/ir.access.csv",
        "wizard/stock_book_report.xml",
    ],
    "images": ["static/description/icon.png"],
    "installable": True,
}
