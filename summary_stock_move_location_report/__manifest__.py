{
    'name': 'Summary Stock Move Location Report',
    'version': '14.0.0.4',
    'description': 'Summary Stock Move Location Report',
    'category': 'Extra Tools',
    'author': 'DataInteger Consultancy Services LLP',
    'maintainer': 'DataInteger Consultancy Services LLP',
    'company': 'DataInteger Consultancy Services LLP',
    'website': 'https://www.datainteger.com',
    'depends': ['sale_management','account', 'stock','report_xlsx'],
    'data': [
        'security/ir.model.access.csv',
        'wizard/stock_move_wizard.xml',
        'reports/report.xml',
    ],
    'license': 'OPL-1',
    'installable': True,
    'application': True,
    'auto_install': False,

}
