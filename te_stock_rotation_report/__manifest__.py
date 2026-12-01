# -*- coding: utf-8 -*-
##############################################################################
#                                                                            #
# Part of Techerp Solutions                                                  #
# See LICENSE file for full copyright and licensing details.                 #
#                                                                            #
##############################################################################
{
    'name': 'Stock Rotation Report, Track Stock Movement, Stock Movement Report',
    'version': '14.0.1.0',
    'summary': '''
This 
    ''',
    'category': 'Warehouse',
    'description': """
This Module prints Stock Rotation Report, Track Stock Movement, Stock Movement Report in Excel 
    """,
    'author': 'Techerp Solutions',
    'depends': ['stock','sale','purchase'],
    'data': [
        'security/ir.model.access.csv',
        'wizard/te_stock_rotation_report.xml',
    ],
    'images': ['static/description/banner.jpg'],
    'qweb': [],
    'price': 0.00,
    'currency': '',
    'live_test_url': '',
}
