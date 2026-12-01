{
    'name': 'ES TC Journal Entry',
    'version': '14.0.0.2',
    'description': 'es_tc_journal_entry',
    'category': 'Extra Tools',
    'author': 'DataInteger Consulting Services',
    'maintainer': 'DataInteger Consulting Services',
    'company': 'DataInteger Consulting Services',
    'website': 'https://www.datainteger.com',
    'depends': ['base', 'account', ],
    'data': [
        'security/ir.model.access.csv',
        'wizard/credit_target_wizard.xml',
        'views/account_journal_views.xml',
    ],
    'installable': True,
    'application': True,
}
