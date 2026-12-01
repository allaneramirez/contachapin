# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.
{
    'name': "Landed Cost Report",
    'author': 'Softhealer Technologies',
    'website': 'https://www.softhealer.com',
    "support": "support@softhealer.com",
    'category': 'Warehouse',
    'version': '14.0.1',
    "summary": "Landed Cost Report Landed Cost Management Landed Cost Analysis Multiple Landed Cost Report Generate Landed Cost Report Additional Costs Report Valuation Adjustment Report Odoo",
    "description": """This module helps to print landed cost PDF report. Landed cost report shows additional costs & valuation adjustments details.""",
    'images': ['static/description/background.png', ],
    "depends": ["stock", "stock_landed_costs"],
    "data": [
        'report/sh_landed_cost_report.xml',
    ],
    "application": True,
    "installable": True,
    "auto_install": False,
    "price": 20,
    "license": "OPL-1",
    "currency": "EUR"
}
