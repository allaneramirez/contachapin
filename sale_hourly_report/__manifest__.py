# -*- coding: utf-8 -*-
{
    'name': "Sales Hourly Report",

    'summary': """Get the sales report by hours""",

    'description': """This module gives you the an option to get hourly sales order reports, which means which orders 
    are placed in a particular hour.""",

    'author': 'ErpMstar Solutions',
    'category': 'Sales',
    'version': '1.1',


    # any module necessary for this one to work correctly
    'depends': ['base','sale_management'],

    # always loaded
    'data': [
        'views/views.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
    ],
    'images': ['static/description/banner.jpg'],
    'application': True,
    'installable': True,
    'website': '',
    'auto_install': False,
    'price': 15,
    'currency': 'EUR',
}
