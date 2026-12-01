from odoo import fields, models


class Monthlyinvoicetarget(models.Model):
    _name = 'monthly.invoice.target'
    _description = 'Monthly invoice target'
    _rec_name = 'name'

    name= fields.Char("Name")
    monthly_id = fields.Char(string="Monthly")
    start_date = fields.Date(string="Start Date")
    end_date = fields.Date(string="End Date")
    journal_id = fields.Many2many('account.journal', 'journal_monthly_rel', string="Journal's")
    invoice_target_amount = fields.Float("Invoice Target Amount")

