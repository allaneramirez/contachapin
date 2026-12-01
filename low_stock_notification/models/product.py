from odoo import models, fields


class ProductTemplate(models.Model):
    _inherit = "product.template"

    is_set_min_qty = fields.Boolean(string="Set Minimum Qty?")
    min_qty = fields.Float(string="Minimum Qty")
