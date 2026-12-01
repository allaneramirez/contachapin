# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.
{
    "name": "Quick Sales Accounting Informations",
    "author": "Softhealer Technologies",
    "website": "https://www.softhealer.com",
    "support": "support@softhealer.com",
    "category": "Sales",
    "summary": "Sale Accounting Detail, See Sale Order invoice Information, Display Payment Detail App, Sale Order Account Data Module, SO Display Account Data Odoo",
    "description": """
Do you want to display invoice and payment details in the sales order? This module allows viewing invoices and payment details in the sales order. cheers!
 Quick Sale Accounting Information Odoo, Sale Order Accounting Detail Odoo
 View Sale Accounting Detail, See Purchase Order Invoice Information, Display Payment Detail On Sale Order Module, SO Display Account Data Odoo
 Sale Accounting Detail, See Sale Order invoice Information, Display Payment Detail App, Sale Order Account Data Module, SO Display Account Data Odoo
                    """,
    "version": "14.0.2",
    "depends": [
        "sale_management",
    ],
    "application": True,
    "data": [
        'views/sh_sale_config_settings_view.xml',
        'views/sh_sale_order_view.xml',
    ],
    'images': ['static/description/background.png', ],
    "live_test_url": "https://youtu.be/hbwwWC9A3Xo",
    "license": "OPL-1",
    "auto_install": False,
    "installable": True,
    "price": 20,
    "currency": "EUR"
}
