{
    'name': 'Invoice Create and Edit Restriction',
    'version': '14.0.1.0',
    'description': 'restricts the invoice "create" button only to a specific group',
    'category': 'Extra Tools',
    'author': 'DataInteger Consultancy Services LLP',
    'maintainer':  'Allan Ramirez / Exetic Soluciona',
    'company':  'DataInteger Consultancy Services LLP',
    'website': 'https://www.exeticsoluciona.com',
    'depends': ['account'],
    'data': [
        'security/security.xml',
        'views/account_move_views.xml',
     ],
    'license': 'OPL-1',
    'installable': True,
    'application': True,
    'auto_install': False,

}
