# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.

{
    "name":
    "Cancel Sale orders | Cancel SO",
    "author":
    "Softhealer Technologies",
    "website":
    "https://www.softhealer.com",
    "support":
    "support@softhealer.com",
    "category":
    "Sales",
    "license":
    "OPL-1",
    "summary":
    "",
    "description":
    """.""",
    "version":
    "14.0.3",
    "depends": [
        "sale_management","sesion_ventas",
    ],
    "application":
    True,
    "data": [
        'security/sale_security.xml',
        'data/data.xml',
        'views/sale_config_settings.xml',
        'views/views.xml',
    ],
    "auto_install":
    False,
    "installable":
    True,
    "price":
    20,
    "currency":
    "EUR"
}
