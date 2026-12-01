# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.
{
    "name": "Restrict Out Stock Product Sales",
    "author": "Softhealer Technologies",
    "website": "https://www.softhealer.com",
    "support": "support@softhealer.com",
    "category": "Warehouse",
    "summary": """Restrict Out Product Sales, Check Product Quantity Module, Product On Hand Quantity App, Get Forecasted Goods Quantity, Low Stock Alert, Search Product Quantity Odoo""",
    "description": """Currently in odoo there is no any feature for out stock restrict in sale. This module will provide that feature. This module provide two different way of check qty like 1)Basis on Forcast QTY 2)Basis on On Hand QTY. It will not allow to make sale order if there is not enough product quantity in stock and raise a warninng.
 Restrict Out Product Sales Odoo
 Check Product Quantity Module, Find On Hand Product Quantity, Get Forecasted Goods Quantity, Stock Warning For Low Stock, Search Quantity Of Product Odoo.
 Check Product Quantity Module, Product On Hand Quantity App, Get Forecasted Goods Quantity, Low Stock Alert, Search Product Quantity Odoo.
""",
    "version": "14.0.3",
    "depends": [
        "sale_management",
        "sale_stock",
    ],
    "application": True,
    "data": [
        "views/res_config_settings.xml",
        'views/sale_order_inherit_view.xml',
    ],
    "images": ["static/description/background.png", ],
    "live_test_url": "https://www.youtube.com/watch?v=xWb5Pc29C6M&feature=youtu.be",
    "license": "OPL-1",
    "auto_install": False,
    "installable": True,
    "price": 20,
    "currency": "EUR"
}
