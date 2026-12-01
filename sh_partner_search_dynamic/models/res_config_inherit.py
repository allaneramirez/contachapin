# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.
from odoo import models, fields


class ResCompanyInherit(models.Model):
    _inherit = 'res.company'

    partner_dynamic_fields = fields.Many2many('ir.model.fields', 'res_company_ir_model_partner_dynamic_rel', string='Res Partner Fields', domain=[
                                              ('model_id.model', '=', 'res.partner'), ('ttype', '=', 'char')])


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    partner_dynamic_fields = payment_ids = fields.Many2many(related='company_id.partner_dynamic_fields', string="Res Partner Fields", readonly=False, domain=[
                                                            ('model_id.model', '=', 'res.partner'), ('ttype', '=', 'char')])
