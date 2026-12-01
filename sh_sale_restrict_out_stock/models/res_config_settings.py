# -*- coding: utf-8 -*-
# Copyright (C) Softhealer Technologies.

from odoo import fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    product_out_of_stock = fields.Boolean(
        "Restrict Product Out of stock?", default=True)
    stock_check = fields.Selection([('basis_of_on_hand_qty', 'On Basis of on Hand Quantity'),
                                    ('basis_of_forcasted_qty', 'On Basis of Forcasted Quantity')], string="Stock Check")


    sh_sale_restrict_out_stock_is_low_stock_warning_sale = fields.Boolean(
        "Enable Low Stock(Not enough inventory!) Warning In Sales", default=False)
    
    
class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    product_out_of_stock = fields.Boolean(
        related="company_id.product_out_of_stock", string="Restrict Product Out of stock?", readonly=False)
    stock_check = fields.Selection(
        related="company_id.stock_check", string="Stock Check", readonly=False)

    sh_sale_restrict_out_stock_is_low_stock_warning_sale = fields.Boolean(
        "Enable Low Stock(Not enough inventory!) Warning In Sales", 
        related="company_id.sh_sale_restrict_out_stock_is_low_stock_warning_sale", 
        readonly=False)
    