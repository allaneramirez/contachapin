# -*- coding: utf-8 -*-
{
    'name': 'Read-only Discount on line',
    'summary': "Read-only Discount in Sale Order Line & Invoice lines",
    'description': "Read-only Discount in Sale Order Line & Invoice lines",

    'author': 'iPredict IT Solutions Pvt. Ltd.',
    'website': 'http://ipredictitsolutions.com',
    'support': 'ipredictitsolutions@gmail.com',

    'category': 'Sales',
    'version': '14.0.0.1.0',
    'depends': ['sale_management'],

    'data': [
        'security/sale_invoice_readonly_discount.xml',
        'views/sale_readonly_discount.xml',
        'views/invoice_readonly_discount.xml',
    ],

    'license': "OPL-1",
    'price': 10,
    'currency': "EUR",

    'auto_install': False,
    'installable': True,

    'images': ['static/description/banner.png'],
    'pre_init_hook': 'pre_init_check',
}
