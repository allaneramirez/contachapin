# -*- coding: utf-8 -*-
# Copyright (C) Softhealer Technologies.
{
    "name": "Sales Barcode Scanner",
    "author": "Softhealer Technologies",
    "website": "https://www.softhealer.com",
    "support": "support@softhealer.com",
    "version": "14.0.2",
    "license": "OPL-1",
    "category": "Sales",
    "summary": """reference number quotation, sale order barcode scanner, scan so barcode module, scan reference no sales order, sale order barcode scan, scan barcode quote odoo""",

    "description": """
    Do your time-wasting in sales operations by manual product selection? So here are the solutions these modules useful do quick operations of sales barcode scanner. You no need to select the product and do one by one. scan it and you do! So be very quick in all operations of odoo and cheers!""",

    "depends": [
                "sale_management",
                "barcodes",
                "sh_product_qrcode_generator",
    ],

    "data": [
        "views/assets.xml",
        "views/sale_view.xml",
        "views/res_config_settings_views.xml",
    ],
    "images": ["static/description/background.png", ],
    "live_test_url": "https://youtu.be/J8WmUlimcYU",
    "installable": True,
    "application": True,
    "autoinstall": False,
    "price": 17,
    "currency": "EUR",
}
