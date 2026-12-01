{
    'name': 'Bisel Fields',
    'version': '14.1.1.0',
    'depends': ['base', 'stock','sale', 'account', 'account_payment', 'l10n_gt_extra'],
    'description': """
        bisel_fields
    """,
    "author": "Exetic Soluciona / Allan Ramirez ",
    "website": "https://wwww.exeticsoluciona.com",
    'category': '',
    'data': [
        'security/ir.model.access.csv',
        'security/security.xml',
        'views/product_view.xml',
        'views/account_payment.xml',
        'views/stock.xml',
    ],
    'installable': True,
    'application': True,

}
