# -*- coding: utf-8 -*-


# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
{
    'name': 'Dynamic Print Cheque - Check writing',
    'version': '14.0.7.0',
    'sequence':1,
    'category': 'Account',
    'description': """

    """,
    'author': 'DevIntelle Consulting Service Pvt.Ltd',
    'customized by': 'Allan Ramirez / Exetic Soluciona',
    'website': 'https://www.exeticsoluciona.com',
    'summary':'Cheque Printing',
    'depends': ['account','print_voucher'],
    'data': [
        'security/ir.model.access.csv',
        'wizard/print_cheque_wizard_views.xml',
        'views/report_print_cheque.xml',
        'views/report_menu.xml',
        'views/cheque_setting_view.xml',
        'views/account_vocher_view.xml',
    ],
    'demo': [],
    'test': [],
    'css': [],
    'qweb': [],
    'js': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'price':285.0,
    'currency':'EUR',
}
