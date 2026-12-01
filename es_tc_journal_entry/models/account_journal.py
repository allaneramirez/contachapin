from odoo import api, fields, models


class AccountJournal(models.Model):
    _inherit = "account.journal"

    tc_transient_account_id = fields.Many2one('account.account', string="Transient Account")
    normal_commission_percentage = fields.Float(string="Ordinary percentage")

    perc_commission_2_installments = fields.Float(string="2 installments percentage")
    perc_commission_3_installments = fields.Float(string="3 installments percentage")
    perc_commission_6_installments = fields.Float(string="6 installments percentage")
    perc_commission_9_installments = fields.Float(string="9 installments percentage")
    perc_commission_12_installments = fields.Float(string="12 installments percentage")
    perc_commission_18_installments = fields.Float(string="18 installments percentage")
    perc_commission_24_installments = fields.Float(string="18 installments percentage")

    tax_wildholding_percentage = fields.Float(string="VAT withholding percentage")

    commission_account_id = fields.Many2one('account.account',string="Account Commission")
    tax_wilholding_account_id = fields.Many2one('account.account',string="Account Wilholding")
