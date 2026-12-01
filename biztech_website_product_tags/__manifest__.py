# -*- coding: utf-8 -*-
# Part of AppJetty. See LICENSE file for full copyright and licensing details.

{
    'name': 'Product Tag Manager',
    'description': '''Product Tag Manager
product tag manager,product tags, multiple product tag, different product tag manager, Website Product tags, Filter Products By Tags, Product Tags Filtration ,Product Tags Filter''',
    'summary': 'Product Tag Manager',
    'category': 'Website',
    'version': '14.0.1.0.1',
    'author': 'AppJetty',
    'license': 'OPL-1',
    'website': 'https://www.appjetty.com',
    'depends': [
        'sale_management',
        'website_sale',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/product_view.xml',
        'views/templates.xml',
    ],
    'images': ['static/description/splash-screen.png'],
    'application': True,
    'price': 15.00,
    'currency': 'EUR',
    'support': 'support@appjetty.com',
}
