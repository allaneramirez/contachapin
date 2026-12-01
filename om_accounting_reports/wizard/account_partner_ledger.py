# -*- coding: utf-8 -*-

from odoo import fields, models, api, _


class AccountPartnerLedger(models.TransientModel):
    _inherit = "account.report.partner.ledger"

    @api.onchange('target_move', 'reconciled', 'journal_ids', 'date_from', 'date_to')
    def onchange_clear(self):
        self.report_details = ''

    def _view_report(self, data):
        data = self._get_report_data(data)
        report_details = self.env.ref('accounting_pdf_reports.action_report_partnerledger').\
            _render_qweb_html(docids=None, data=data)[0]
        self.report_details = report_details

