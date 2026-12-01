# -*- coding: utf-8 -*-
#
#    OpenERP, Open Source Management Solution
#    Copyright (C) 2019 OM Apps 
#    Email : omapps180@gmail.com
#################################################

{
    'name': 'Disable Quick Create partner',
    'category': 'Sales',
    'version': '14.0.1.0',
    'sequence':5,
    'summary': "Plugin Will help to disable create partner in sale, purchase and invoice, Restrict Create Partner, Restric Create Quick Partner, Quick Partner, Restrict Partner Create, Partner Create,Partner Sale, Partner Purchase, Partner Invoice",
    'description': "Plugin will help to Disable quick create partner for user",
    'author': 'OM Apps',
    'website': '',
    'depends': ['sale_management','purchase','account'],
    'data': [
        'security/security.xml',
        'views/sale_views.xml',
        'views/purchase_views.xml',
        'views/invoice_views.xml',
        'views/account_payment_views.xml',
    ],
    'installable': True,
    'application': True,
    'images' : ['static/description/banner.png'],
    "price": 4,
    "currency": "EUR",
}
# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
