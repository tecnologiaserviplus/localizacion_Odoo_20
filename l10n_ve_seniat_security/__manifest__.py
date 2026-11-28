{
    'name': 'Venezuela - Seguridad SENIAT',
    'version': '20.0.1.0.0',
    'category': 'Localization',
    'summary': 'Configuración estricta de permisos y roles (Providencia 0071)',
    'description': """
        Este módulo automatiza la creación de roles, restricciones y reglas de registro 
        para cumplir con las normativas del SENIAT (inmutabilidad y segregación de funciones).
    """,
    'author': 'Antigravity / Odoo Community',
    'license': 'LGPL-3',
    'depends': ['base', 'account', 'sale', 'purchase', 'stock', 'point_of_sale'],
    'data': [
        'security/res_groups.xml',
        'security/ir.access.csv',
        
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    "images": ["static/description/icon.png"],
}
