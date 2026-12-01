# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.
{
    "name": "Top Selling Product",
    "author": "Softhealer Technologies",
    "website": "https://www.softhealer.com",
    "support": "support@softhealer.com",
    "category": "Sales",
    "summary": """best sell products app, top products analysis module,Top Sell Product Analysis, Highest Selling Products App, Compare Top Product, Top Selling Product By Date, Best Product Based On Time, Top Sell Product By Quantity Odoo""",
    "description": """This module is useful to do an analysis of your present as well as past product selling. you can easily compare between products sold between 2 periods. you can easily identify which products sold and how many times its sold. We have given a new view to see top selling products. You can easily get an analysis report of top-selling products in pdf or excel file. easy to filter records by no of items, total qty sold, sales channels. you can easily apply from date and to date. Feature Of Highest Selling Products Odoo, Compare Top Products Module, Information Of Best Products, Top Selling Product By Date, Find Best Product Based On Time, Get Top Most Sell Product Based On Quantity.
 Top Sell Product Analysis, Highest Selling Products App, Compare Top Products Module, Best Sell Products, Top Selling Product By Date, Best Product Based On Time, Top Sell Product By Quantity. """,
    "version": "14.0.2",
    "depends": [
                "sale_management",
    ],
    "application": True,
    "data": [
        "security/ir.model.access.csv",
        "wizard/top_selling_wizard.xml",
        "views/top_selling_view.xml",
        "report/top_selling_product_report.xml",
        "report/report_xlsx_view.xml",
    ],
    "images": ["static/description/background.png", ],
    "license": "OPL-1",
    "auto_install": False,
    "installable": True,
    "price": 30,
    "currency": "EUR"
}
