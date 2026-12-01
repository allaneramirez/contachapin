# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class HrSalaryRule(models.Model):
    _inherit = 'hr.salary.rule'

    custom_analytic_tag_ids = fields.Many2many(
    	'account.analytic.tag', 
    	string='Analytic Tags', 
    	copy=True
    )

