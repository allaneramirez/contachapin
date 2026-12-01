# -*- coding: utf-8 -*-
# Part of AppJetty. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class ProductTags(models.Model):
    _name = 'biztech.product.tags'
    _order = "sequence"
    _description = 'Products Tags'

    name = fields.Char(string="Tag Name", help="Tag Name", required=True, translate=True)
    active = fields.Boolean(
        string="Active", help="Enable or Disable tag from website", default=True)
    sequence = fields.Integer(
        string="Sequence", help="You can define sequence of tags you want to show tags")
    product_ids = fields.Many2many('product.template', string='Products', required=True)

    _sql_constraints = [('unique_tag_name', 'unique(name)', 'Tag name should be unique..!'), ]


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    tag_ids = fields.Many2many('biztech.product.tags', string="Tags")
