# -*- coding: utf-8 -*-

{
    "name": "Discount limit per user or product",
    "author": "Exetic Soluciona",
    "maintener": "Exetic Soluciona / Allan Ramirez",
    "website": "https://www.exeticsoluciona.com",
    "support": "aramirez@exeticsoluciona.com",
    "category": "Sales",
    "summary": """
This module adds global discounts that can be pre-defined, allows to set a maximum discount limit per user and a maximum discount limit per product. 
""",
    "description": """
This module adds global discounts that can be pre-defined, allows to set a maximum discount limit per user and a maximum discount limit per product. 
""",
    "version": "14.0.6",
    "license": "GPL-3",
    "depends": ["sale_management"],
    "application": True,
    "data": [
        "views/sh_product_view.xml",
        "views/res_config_settings.xml",
        "views/sh_product_discount.xml",
        "views/res_user_views.xml",
        "security/ir.model.access.csv",
    ],
    "auto_install": False,
    "installable": True,
}
