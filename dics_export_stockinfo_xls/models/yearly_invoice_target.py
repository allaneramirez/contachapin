from odoo import fields, models

class Yearlyinvoicetarget(models.Model):
    _name = 'yearly.invoice.target'
    _description = "Yearly invoice target"
    _rec_name = "name"

    name = fields.Char("Name")
    fiscal_year_id = fields.Many2one('account.fiscal.year', "Fiscal Year")
    journal_id = fields.Many2many('account.journal', 'journal_yearly_rel', string="Journal's")
    invoice_target_amount = fields.Float("Invoice Target Amount")


