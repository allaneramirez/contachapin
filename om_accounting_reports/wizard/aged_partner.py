# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class AccountAgedTrialBalance(models.TransientModel):
    _inherit = 'account.aged.trial.balance'

    @api.onchange('target_move', 'result_selection',
                  'date_from', 'period_length')
    def onchange_clear(self):
        self.report_details = ''

    def _view_report(self, data):
        data = self._get_report_data(data)
        report_details = self.env.ref('accounting_pdf_reports.action_report_aged_partner_balance').\
            with_context(active_model='account.aged.trial.balance',active_id=self.id)._render_qweb_html(docids=None, data=data)[0]
        self.report_details = report_details

