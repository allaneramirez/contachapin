from odoo import fields, models


class Weeklyinvoicetarget(models.Model):
    _name = 'weekly.invoice.target'
    _description = "Weekly invoice target"
    _rec_name = 'name'

    name = fields.Char("Name")
    weekly_id = fields.Char(string="Weekly")
    start_date =fields.Date(string="Start Date")
    end_date = fields.Date(string="End Date")
    journal_id = fields.Many2many('account.journal', 'journal_weekly_rel', string="Journal's")
    invoice_target_amount = fields.Float("Invoice Target Amount")

