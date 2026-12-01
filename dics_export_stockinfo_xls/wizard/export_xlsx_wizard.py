from odoo import fields, models, api
import json


class AccountInvoice(models.Model):
    _inherit = 'account.move'

    period_id = fields.Many2one('account.fiscal.year', string="Fiscal Year")


class StockReport(models.TransientModel):
    _name = "wizard.stock.history"
    _description = "Target Invoice Report"

    journal_ids = fields.Many2many('account.journal', 'journal_wiz_rel', string="Journal's",
                                   domain=[('type', '=', 'sale')])
    date_option = fields.Selection(
        [('yearly', 'Anual'), ('monthly', 'Mensual'), ('weekly', 'Semanal'), ('daily', 'Diario'), ('hourly', 'Hourly')],
        string="Date Option")
    sales_persons_ids = fields.Many2many('res.users', 'sales_persons_wiz_rel', string="Sales Person" ,store=True)
    daily_date = fields.Date(string="Daily Date")
    yerly_invoice_id = fields.Many2one('yearly.invoice.target', "Fiscal Year")
    monthly_invoice_id = fields.Many2one('monthly.invoice.target', "Monthly")
    weekly_invoice_id = fields.Many2one('weekly.invoice.target', "Weekly")
    daily_invoice_id = fields.Many2one('daily.invoice.target', "Date")
    start_date = fields.Date(string="Start Date")
    end_date = fields.Date(string="End Date")


    @api.onchange('date_option', 'yerly_invoice_id', 'monthly_invoice_id', 'weekly_invoice_id', 'daily_invoice_id')
    def _onchange_date_option(self):
        for rec in self:
            if rec.date_option == 'yearly':
                rec.journal_ids = rec.yerly_invoice_id.journal_id
            elif rec.date_option == 'monthly':
                rec.journal_ids = rec.monthly_invoice_id.journal_id
                rec.start_date = rec.monthly_invoice_id.start_date
                rec.end_date = rec.monthly_invoice_id.end_date
            elif rec.date_option == 'weekly':
                rec.journal_ids = rec.weekly_invoice_id.journal_id
                rec.start_date = rec.weekly_invoice_id.start_date
                rec.end_date = rec.weekly_invoice_id.end_date
            elif rec.date_option == 'daily':
                rec.journal_ids = rec.daily_invoice_id.journal_id

    def export_xls(self):
        context = self._context
        datas = {'ids': context.get('active_ids', [])}
        datas['model'] = 'account.move'
        datas['form'] = self.read()[0]
        for field in datas['form'].keys():
            if isinstance(datas['form'][field], tuple):
                datas['form'][field] = datas['form'][field][0]
        if context.get('xls_export'):
            return self.env.ref('dics_export_stockinfo_xls.stock_xlsx').report_action(self, data=datas)

