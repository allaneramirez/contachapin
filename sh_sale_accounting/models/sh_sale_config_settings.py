# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.

from odoo import models, fields


class ShResCompany(models.Model):
    _inherit = 'res.company'

    sh_display_invoice_details = fields.Boolean("Display Invoice Details")
    sh_display_payment_details = fields.Boolean("Display Payment Details")


class ShResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    sh_display_invoice_details = fields.Boolean(
        related="company_id.sh_display_invoice_details", string="Display Invoice Details", readonly=False)
    sh_display_payment_details = fields.Boolean(
        related="company_id.sh_display_payment_details", string="Display Payment Details", readonly=False)
