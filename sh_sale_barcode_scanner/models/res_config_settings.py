# -*- coding: utf-8 -*-
# Copyright (C) Softhealer Technologies.

from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    # sale
    sh_sale_barcode_scanner_type = fields.Selection(
        related='company_id.sh_sale_barcode_scanner_type', string='Product Scan Options (sale)',translate=True,readonly=False)

    sh_sale_barcode_scanner_last_scanned_color = fields.Boolean(
        related='company_id.sh_sale_barcode_scanner_last_scanned_color',
        string='Last scanned Color? (sale)', readonly=False)

    sh_sale_barcode_scanner_move_to_top = fields.Boolean(
        related='company_id.sh_sale_barcode_scanner_move_to_top',
        string='Last scanned Move To Top? (sale)', readonly=False)

    sh_sale_barcode_scanner_warn_sound = fields.Boolean(
        related='company_id.sh_sale_barcode_scanner_warn_sound',
        string='Warning Sound? (sale)', readonly=False)

    sh_sale_barcode_scanner_auto_close_popup = fields.Integer(
        related='company_id.sh_sale_barcode_scanner_auto_close_popup',
        string='Auto close alert/error message after (sale)', readonly=False)
