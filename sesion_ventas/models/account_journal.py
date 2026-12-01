# -*- coding: utf-8 -*-
from odoo import api, fields, models, _

class AccountJournal(models.Model):
    _inherit = "account.journal"

    tipo_pago = fields.Selection([
            ('efectivo', 'Efectivo'),
            ('exeniva', 'Exención IVA'),
            ('deposito', 'Deposito bancario'),
            ('cheque', 'Cheque Recibido'),
            ('certificados', 'Certificados de Regalo'),
            ('promociones', 'Promociones CC'),
            ('visa_link', 'Visa en Link'),
            ('qpay', 'Qpay Pro'),
            ('tarjeta_credito_visa', 'Tarjeta de credito Visanet'),
            ('tarjeta_credito_credomatic', 'Tarjeta de credito Credomatic'),
            ('transferencia_bancaria', 'Transferencia bancaria'),
            ('notas_credito', 'Notas de Crédito')],
            "Tipo de pago")