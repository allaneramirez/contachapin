# -*- coding: UTF-8 -*-
{
    'name': 'Purchase Landed Cost',
    'summary': "Purchase Landed Cost,Landed Cost,Stock Landed Cost,Landed Cost,Stock Operations",
    'category': 'Tools',
    'version': '14.0.0.1',
    'sequence': 1,
    'author': "Evozard",
    'website': 'http://evozard.com/',
    'license': 'OPL-1',
    'price': 35,
    'currency': 'USD',
    'support':'support@evozard.com',
    'description': """
        Using this module, User can setup levels of approval on Bill of Material(BOM).
        User can define the approval levels, like first,second,third... and with each level,
        user can set up that who will be the approver of each level in terms of designation, 
        like Team Leader, Manager, etc.
    """,
    'depends': ['base','stock','product','stock_landed_costs',],
    'data': [
    ],
    'images': ["static/description/banner.png"],
    'installable': True,
    'application': False,
    'auto_install': False,

}
