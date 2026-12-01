# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.

from odoo import models, fields


class ShSaleOrder(models.Model):
    _inherit = 'sale.order'

    sh_invoice = fields.Boolean(
        'Invoice', related="company_id.sh_display_invoice_details", store=True)
    sh_payment = fields.Boolean(
        'Payment', related="company_id.sh_display_payment_details", store=True)
    sh_payment_ids = fields.Many2many(
        'account.payment', string="Payments", compute='_compute_payment_details')

    def _compute_payment_details(self):
        if self:
            for rec in self:
                rec.sh_payment_ids = False
                invoices = rec.mapped('invoice_ids')
                payments = []
                if invoices:
                    for invoice in invoices:
                        payment = self.env['account.payment'].sudo().search(
                            [('ref', '=', invoice.name), ('partner_id', '=', invoice.partner_id.id)], limit=1)
                        if payment:
                            payments.extend(payment.ids)
                rec.sh_payment_ids = [(6, 0, payments)]
