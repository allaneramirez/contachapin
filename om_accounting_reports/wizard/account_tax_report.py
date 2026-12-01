# -*- coding: utf-8 -*-

from odoo import models, api


class AccountTaxReport(models.TransientModel):
    _inherit = 'account.tax.report.wizard'

    @api.onchange('target_move', 'date_from', 'date_to')
    def onchange_clear(self):
        self.report_details = ''

    def _view_report(self, data):
        report_details = self.env.ref('accounting_pdf_reports.action_report_account_tax').\
            _render_qweb_html(self, data=data)[0]
        self.report_details = report_details
