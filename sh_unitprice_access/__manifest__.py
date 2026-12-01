# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.
{
    "name": "Sales Price Access",
    "author": "Softhealer Technologies",
    "customized by": "Allan Ramirez",
    "license": "OPL-1",
    "website": "https://www.exeticsoluciona.com",
    "support": "support@softhealer.com",
    "category": "Sales",
    "summary": "Restrict the unit price to a permission group, "
               "the warehouse manager can define products that the price can be edited.",
    "description": """""",
    "version": "14.0.1",
    "depends": ["sale_management","stock"],
    "application": True,
    "data": [
        'security/unit_price_security.xml',
        'views/sale_order_views.xml',
        'views/product_template.xml'
    ],
    "images": ["static/description/background.png", ],
    "live_test_url": "https://youtu.be/DuuAEE6uq4E",     
    "auto_install": False,
    "installable": True,
    "price": 15,
    "currency": "EUR"
}
