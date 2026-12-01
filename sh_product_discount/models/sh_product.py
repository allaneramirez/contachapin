# -*- coding: utf-8 -*-

from odoo import models, fields, api,_

class ShProductTemplate(models.Model):
    _inherit = "product.template"

    sh_disc_type = fields.Selection(
        selection=[("fix", "Amount"),
                   ("per", "Percentage")],
        string="Discount Type")
    sh_disc_val = fields.Float("Discount Value")

class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    global_discount_id=fields.Many2one('sh.product.discount','Global Discount')

    @api.onchange("product_id", "discount")
    def onchange_pro_qty(self):
        if self:
            if not self.order_id.global_discount_id:
                    for rec in self:
                        if rec.env.user.discount_restriction_type == 'per product':
                            check_disc = False
                            if rec.discount:
                                check_disc = rec.discount
                            if rec.product_id.sh_disc_type == "fix":
                                rec.price_unit = rec.product_id.list_price
                                if rec.price_unit != 0.0:
                                    dis_per = (rec.product_id.sh_disc_val /
                                            rec.price_unit)*100
                                    if check_disc:
                                        if check_disc > round(dis_per,2):
                                            rec.discount = 0.00
                                            if self.env.company.is_enable_discount_war_msg and self.env.company.discount_war_msg:
                                                return {'warning': {
                                                    'title': _("Warning."),
                                                    'message': "%s" % (self.env.company.discount_war_msg)
                                                }}

                            if rec.product_id.sh_disc_type == "per":
                                if check_disc:
                                    if check_disc > rec.product_id.sh_disc_val:
                                        rec.discount = 0.00
                                        if self.env.company.is_enable_discount_war_msg and self.env.company.discount_war_msg:
                                            return {'warning': {
                                                'title': _("Warning."),
                                                'message': "%s" % (self.env.company.discount_war_msg)
                                            }}

                        if rec.env.user.discount_restriction_type == 'per user':
                            check_disc = False
                            if rec.discount:
                                check_disc = rec.discount
                                if check_disc:
                                    if check_disc > self.env.user.max_disc_limit:
                                        rec.discount = 0.00
                                        if self.env.company.is_enable_discount_war_msg and self.env.company.discount_war_msg:
                                            return {'warning': {
                                                'title': _("Warning."),
                                                'message': "%s" % (self.env.company.discount_war_msg)
                                            }}



    @api.onchange('product_id')
    def product_id_change(self):
        res=super(SaleOrderLine,self).product_id_change()
        if self:
            if self.order_id.global_discount_id:
                self.discount=self.global_discount_id.sh_discount
                self.global_discount_id=self.order_id.global_discount_id
        return res

    @api.onchange('global_discount_id')
    def onchange_global_discount_id(self):
        self.discount=self.global_discount_id.sh_discount