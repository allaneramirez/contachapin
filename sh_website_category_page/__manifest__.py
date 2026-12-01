# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.
{
    "name": "Website Category Page",
    "author": "Softhealer Technologies",
    "website": "https://www.softhealer.com",
    "support": "support@softhealer.com",
    "version": "14.0.3",
    "category": "Website",
    "summary": "Shop Category page, Category page, E-commerce Category page, Odoo Category Page, Website Category page,ecommerce Category page, website categories, category page on shop Odoo",
    "description": """This module useful to show category page for shop.Are you running the store with a large catalog of products? Wanna bring store usability to new high level? Than This module useful to show category page for shop. It's provide easy catalog images to make the display of categories list more presentable.Grab users attention on your store page, providing them with the immediate loadable categories listing. The default odoo category bar in shop doesn't provide a user-friendly way to browse catalogs. Our extension allows you to use better navigation displaying all categories list on the category page.""",
    "depends": [
        'website_sale'
    ],
    "data": [
        'views/website_config_settings.xml',
        'views/website_product_category.xml',
        'views/website_shopby_category.xml',
        'data/website_category_menu.xml',
    ],
    "images": ['static/description/background.png', ],
    "license": "OPL-1",
    "auto_install": False,
    "application": True,
    "installable": True,
    "price": 25,
    "currency": "EUR",
}
