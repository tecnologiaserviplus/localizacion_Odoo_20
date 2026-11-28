{
    "name": "Venezuela - Contactos",
    "summary": """
       Módulo para información de contactos de Venezuela
    """,
    "license": "LGPL-3",
    "author": "tecnologiaserviplus",
    "website": "https://serviplusve.com/",
    "category": "Contacts/Contacts",
    "version": "20.0.1.3.0",
    "depends": ["base", "contacts", "account", "l10n_ve_rate", "l10n_ve_location"],
    "data": [
        "security/ir.access.csv",
        "views/res_partner.xml",
        "views/res_config_settings.xml",
    ],
    "images": ["static/description/icon.png"],
    "application": True,
}
