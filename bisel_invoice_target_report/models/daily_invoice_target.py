from odoo import fields, models


class Dailyinvoicetarget(models.Model):
    _name = 'daily.invoice.target'
    _description = "Daily invoice target"
    _rec_name = 'name'

    name = fields.Char("Name")
    date = fields.Date(string="Date")
    journal_id = fields.Many2many('account.journal','journal_daily_rel',string="Journal's")
    invoice_target_amount = fields.Float("Invoice Target Amount")

