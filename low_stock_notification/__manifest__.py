# -*- coding: utf-8 -*-
# © 2018-Today Aktiv Software (http://www.aktivsoftware.com).
{
    'name': "Product Low Stock Notification",

    'summary': """
        Send Low stock notifications""",

    'description': """
        Send mail to stock managers of Low product stock with all low stock product and there qty.
    """,

    'author': "Aktiv Software",
    'website': "http://www.aktivsoftware.com",

    'category': 'Warehouse',
    'version': '14.0.1.0.0',
    'license': "OPL-1",
    'price': 10.00,
    'currency': "EUR",

    # any module necessary for this one to work correctly
    'depends': ['sale_management', 'stock'],

    # always loaded
    'data': [
        'data/ir_crone_product.xml',
        'data/mail_template.xml',
        'views/res_setting.xml',
        'views/product_product_views.xml'
    ],
    'images': [
        'static/description/banner.jpg',
    ],
    'auto_install': False,
    'installable': True,
    'application': False,

}
