# -*- coding: utf-8 -*-

from odoo import fields, models, api, _
from odoo.exceptions import UserError

class ResCompany(models.Model):
    _inherit = "res.company"

    is_enable_discount_war_msg = fields.Boolean("Enable Discount Warning.")
    discount_war_msg = fields.Char("Message", translate=True)

    

class ProductDisConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    is_enable_discount_war_msg = fields.Boolean(
        "Enable Discount Warning.",
        related='company_id.is_enable_discount_war_msg',
        readonly=False)
    discount_war_msg = fields.Char(
        'Message',
        related='company_id.discount_war_msg',
        readonly=False, translate=True)



    


