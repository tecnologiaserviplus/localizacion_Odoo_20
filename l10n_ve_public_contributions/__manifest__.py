{
    "name": "Venezuela - Timbre Fiscal y Responsabilidad Social (CRS)",
    "summary": "Registro y contabilización automática de retenciones de Ley de Timbre Fiscal (1x1000) y Aportes de Compromiso de Responsabilidad Social (CRS 3%) de clientes/entes públicos.",
    "version": "20.0.1.0.1",
    "license": "LGPL-3",
    "author": "tecnologiaserviplus",
    "website": "https://serviplusve.com/",
    "category": "Accounting/Localizations",
    "depends": [
        "l10n_ve_base",
        "l10n_ve_accountant",
        "l10n_ve_payment_extension",
    ],
    "data": [
        "security/ir.access.csv",
        "views/res_config_settings_views.xml",
        "views/account_public_contribution_views.xml",
        "views/account_move_views.xml",
        "views/menu.xml",
    ],
    "installable": True,
    "application": False,
}
