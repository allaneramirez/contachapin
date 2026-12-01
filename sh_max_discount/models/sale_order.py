# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.
from odoo import fields, models, api, _
from odoo.exceptions import UserError


class ResUser(models.Model):
    _inherit = 'res.users'

    max_disc_limit = fields.Float(
        "Maximum Sales Discount Limit(For Sales User)")


class SaleOrder(models.Model):
    _inherit = "sale.order.line"

    @api.onchange('discount', 'product_id')
    def onchange_disc(self):
        for rec in self:
            if rec.env.user.max_disc_limit:
                if (rec.discount > self.env.user.max_disc_limit):
                    raise UserError(
                        _('You are not eligible to give discount more than %s %%.') % self.env.user.max_disc_limit)
