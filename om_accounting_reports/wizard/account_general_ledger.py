# -*- coding: utf-8 -*-

from odoo import fields, models, api, _


class AccountReportGeneralLedger(models.TransientModel):
    _inherit = "account.report.general.ledger"

    @api.onchange('target_move', 'display_account', 'sortby', 'initial_balance',
                  'date_from', 'journal_ids')
    def onchange_clear(self):
        self.report_details = ''

    def _view_report(self, data):
        records, data = self._get_report_data(data)
        report_details = self.env.ref('accounting_pdf_reports.action_report_general_ledger'). \
            with_context(active_model='account.aged.trial.balance',active_ids=self.id)._render_qweb_html(records, data=data)[0]
        self.report_details = report_details
