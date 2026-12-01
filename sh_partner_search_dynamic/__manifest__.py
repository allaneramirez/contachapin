# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.

{
    "name": "Partner Search Dynamic",
    "author": "Softhealer Technologies",
    "license": "OPL-1",
    "website": "https://www.softhealer.com",
    "support": "support@softhealer.com",
    "category": "Extra Tools",
    "summary": "Partner Search Dynamic, Clients Custom Search Odoo, Supplier Dynamic Search, Search Clients Field Module, Find Supplier Dynamic Fields App, Search Email, Mobile, Contact Number In Partner Odoo",
    "description": """Sometimes there is a No. of customers so the user has a problem to find a particular customer. So don't worry we have the solution for that we have build a module that can help to find customer using details of the customer like Name, Mobile No, Email and so on, you can add unique fields in general configuration setting and using that unique fields you can find customers. This module can work in sales, purchase, accounting, stock, etc.""",
    "version": "14.0.1",
    "depends": [
        "purchase", "sale_management"
    ],
    "data": [
        "views/res_config_setting_inherit_view.xml",
    ],

    "images": ["static/description/background.png", ],
    "live_test_url": "https://www.youtube.com/watch?v=CLDyCbglzV0&feature=youtu.be",
    "installable": True,
    "application": True,
    "auto_install": False,
    "price": "30",
    "currency": "EUR"
}
