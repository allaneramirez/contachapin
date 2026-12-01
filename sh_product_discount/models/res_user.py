# -*- coding: utf-8 -*-

from odoo import fields, models, api, _
from odoo.exceptions import UserError


class ResUser(models.Model):
    _inherit = 'res.users'

    discount_restriction_type = fields.Selection([('per user', 'Per User'),
                                                  ('per product', 'Per Product')],
                                                 string="Discount Restriction Type")
    max_disc_limit = fields.Float(
        "Maximum Discount Limit")
