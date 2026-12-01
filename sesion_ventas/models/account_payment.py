# -*- coding: utf-8 -*-

from odoo import models, fields, api, exceptions, _

class account_payment(models.Model):
    _inherit = "account.payment"

    def _default_sesion(self):
        return self.env['sesion.ventas'].search([('estado', '=', 'abierto'), ('usuarios_ids', 'in', [self.env.uid])], limit=1)

    sesion_ventas_id = fields.Many2one("sesion.ventas",string="Session",domain="[('estado', '=', 'abierto')]", default=_default_sesion)
    monto_recibido = fields.Float(string="Monto Recibido")

    monto_devolver = fields.Float(string="Vuelto")
    tipo_pago = fields.Selection(related="journal_id.tipo_pago", string="Tipo Pago")

    @api.onchange("monto_recibido","amount")
    def _onchannge_vuelto(self):
        if self.monto_recibido > self.amount:
            self.monto_devolver = self.monto_recibido - self.amount
        if self.monto_recibido <= self.amount:
            self.monto_devolver = 0.00



class AccountPaymentRegister(models.TransientModel):
    _inherit = 'account.payment.register'

    monto_recibido = fields.Float(string="Monto Recibido")

    monto_devolver = fields.Float(string="Vuelto")
    tipo_pago = fields.Selection(related="journal_id.tipo_pago", string="Tipo Pago")

    @api.onchange("monto_recibido", "amount")
    def _onchannge_vuelto(self):
        if self.monto_recibido > self.amount:
            self.monto_devolver = self.monto_recibido - self.amount
        if self.monto_recibido <= self.amount:
            self.monto_devolver = 0.00