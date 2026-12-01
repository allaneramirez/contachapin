# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.tools import config


class AccountPayment(models.Model):
    _inherit = 'account.payment'

    cheque_no = fields.Integer('Cheque No')
    document = fields.Integer(string="Document No")
    no_negociable = fields.Boolean(string="¿No negociable?")


# vim:expandtab:smartindent:tabstop=4:4softtabstop=4:shiftwidth=4:
