# -*- coding: utf-8 -*-

from odoo import fields, models,api,_

class ResCompany(models.Model):
    _name = "sh.product.discount"

    name = fields.Char("Discount Name")
    sh_discount = fields.Float("Global Discount (%)")
    
class SaleOrder(models.Model):
    _inherit = "sale.order"

    global_discount_id=fields.Many2one('sh.product.discount','Global Discount')

    @api.onchange("global_discount_id")
    def onchange_global_disc(self):
        if self.global_discount_id:
            self.order_line.global_discount_id=self.global_discount_id
            self.order_line.discount=self.global_discount_id.sh_discount
        else:
            self.order_line.global_discount_id=False
            self.order_line.discount=self.order_line.global_discount_id.sh_discount
            for record in self.order_line:
                record.onchange_pro_qty()

