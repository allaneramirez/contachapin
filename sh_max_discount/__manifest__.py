# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.
{
    "name": "Sales Maximum Discount Restriction",
    "author": "Softhealer Technologies",
    "license": "OPL-1",
    "website": "https://www.softhealer.com",
    "support": "support@softhealer.com",
    "category": "Sales",
    "summary": "Special Customer Discount Module, Auto Sale Order Discount, Automatic Discount Sales Order Lines, Quotation Line Discount ,SOL Client Discount App, Add SO Discount, Define SO Discount Percentage Odoo",
    "description": """This module allows you to set maximum discounts on the product in the sale order for a particular sales user. If you try to give more than limit than it shows alert. The system will update the value of subtotal based on a discount.""",
    "version": "14.0.2",
    "depends": ["sale_management"],
    "application": True,
    "data": [
        'views/sale_order_views.xml',
    ],
    "images": ["static/description/background.png", ],
    "auto_install": False,
    "installable": True,
    "price": "25",
    "currency": "EUR"
}
