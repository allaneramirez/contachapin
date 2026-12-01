from odoo import _, api, fields, models


class CreditTargetWizard(models.TransientModel):
    _name = 'credit.target.wizard'
    _description = 'Client Target Automatic Journal Entry'

    tc_transient_account_id = fields.Many2one(related="journal_id.tc_transient_account_id",string="Transient Account")
    normal_commission_percentage = fields.Float(string="commission percentage")

    journal_id = fields.Many2one(
        'account.journal',
        string='Journal ID',
    )
    bank_account_id = fields.Many2one(related="journal_id.default_account_id")
    date = fields.Date(string="Date of accounting entry")
    ref = fields.Char(string="Accounting entry reference")

    commission_percentage_to_use = fields.Selection([
        ('normal', 'Normal'),
        ('2_installments', '2 Installments'),
        ('3_installments', '3 Installments'),
        ('6_installments', '6 Installments'),
        ('9_installments', '9 Installments'),
        ('12_installments', '12 Installments'),
        ('18_installments', '18 Installments'),
        ('24_installments', '24 Installments'),
    ])
    tc_commission = fields.Float(string="% Tc Commission", compute='compute_tc_commission', store=True)

    tax_wildholding_percentage = fields.Float(related="journal_id.tax_wildholding_percentage")

    commission_account_id = fields.Many2one(related="journal_id.commission_account_id")
    analytic_account_id = fields.Many2one(
        comodel_name="account.analytic.account", string="Analytic Account"
    )
    tax_wilholding_account_id = fields.Many2one(related="journal_id.tax_wilholding_account_id")

    @api.depends('commission_percentage_to_use')
    def compute_tc_commission(self):
        for rec in self:
            if rec.commission_percentage_to_use:
                if rec.commission_percentage_to_use == 'normal':
                    rec.tc_commission = self.journal_id.normal_commission_percentage
                if rec.commission_percentage_to_use == '2_installments':
                    rec.tc_commission = self.journal_id.perc_commission_2_installments
                if rec.commission_percentage_to_use == '3_installments':
                    rec.tc_commission = self.journal_id.perc_commission_3_installments
                if rec.commission_percentage_to_use == '6_installments':
                    rec.tc_commission = self.journal_id.perc_commission_6_installments
                if rec.commission_percentage_to_use == '9_installments':
                    rec.tc_commission = self.journal_id.perc_commission_9_installments
                if rec.commission_percentage_to_use == '12_installments':
                    rec.tc_commission = self.journal_id.perc_commission_12_installments
                if rec.commission_percentage_to_use == '18_installments':
                    rec.tc_commission = self.journal_id.perc_commission_18_installments
                if rec.commission_percentage_to_use == '24_installments':
                    rec.tc_commission = self.journal_id.perc_commission_24_installments
            else:
                rec.tc_commission = 0
        return

    def action_generate(self):
        active_ids = self.env.context.get('active_ids', [])
        # account = 0
        ac_vals = []
        vals = []
        commission_list = []
        vat_wilholding_list = []
        bank_net_value_list = []
        total_credit = 0
        for active in active_ids:
            account_move_line = self.env['account.move.line'].search([('id', '=', active)])
            for rec in self:
                account_journal = self.env['account.journal'].search([('type', '=', 'bank')])
                commission = round(account_move_line.debit * rec.tc_commission / 100, 2)
                vat_wilholding = round((
                        account_move_line.debit / 1.12 * 12 / 100 * rec.tax_wildholding_percentage / 100), 2)
                bank_net_value = round(account_move_line.debit - commission - vat_wilholding, 2)
                total_credit += account_move_line.debit
                commission_list.append(commission)
                vat_wilholding_list.append(vat_wilholding)
                bank_net_value_list.append(bank_net_value)
        vals.append((0, 0, {
            'account_id': rec.bank_account_id.id,
            'debit': sum(bank_net_value_list)
        }))
        vals.append((0, 0, {
            'account_id': account_journal.tax_wilholding_account_id.id,
            'debit': sum(vat_wilholding_list),
        }))
        vals.append((0, 0, {
            'account_id': account_journal.commission_account_id.id,
            'analytic_account_id': self.analytic_account_id.id,
            'debit': sum(commission_list),
        }))
        vals.append((0, 0, {
            'account_id': rec.tc_transient_account_id.id,
            'credit': total_credit,
        }))
        lead_data = ({
            'move_type': 'entry',
            'journal_id': self.journal_id.id,
            'date': self.date,
            'ref': self.ref,
            'line_ids': vals,
        })

        lead = lead_data
        account_move = self.env['account.move'].create(lead)
        ac_vals.append(account_move.id)
        domain = [('id', 'in', ac_vals)]
        return {
            'name': _('Generate Tc Journal Entries'),
            'domain': domain,
            'res_model': 'account.move',
            'view_mode': 'tree,form',
            'type': 'ir.actions.act_window',
            'views': [(self.env.ref('account.view_move_tree').id, 'tree'), (False, 'form')],
        }
