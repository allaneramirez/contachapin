# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    # sale
    sh_sale_barcode_scanner_type = fields.Selection([
        ('int_ref', 'Internal Reference'),
        ('barcode', 'Barcode'),
        ('sh_qr_code', 'QR Code'),
        ('all', 'All'),
    ], default='barcode', string='Product Scan Options (sale)',translate=True)

    sh_sale_barcode_scanner_last_scanned_color = fields.Boolean(
        string='Last scanned Color? (sale)')

    sh_sale_barcode_scanner_move_to_top = fields.Boolean(
        string='Last scanned Move To Top? (sale)')

    sh_sale_barcode_scanner_warn_sound = fields.Boolean(
        string='Warning Sound? (sale)')

    sh_sale_barcode_scanner_auto_close_popup = fields.Integer(
        string='Auto close alert/error message after (sale)')
