# -*- coding: utf-8 -*-
###############################################################################
#
#   Copyright (C) 2004-today OpenERP SA (<http://www.openerp.com>)
#   Copyright (C) 2016-today Geminate Consultancy Services (<http://geminatecs.com>).
#
#   This program is free software: you can redistribute it and/or modify
#   it under the terms of the GNU Affero General Public License as
#   published by the Free Software Foundation, either version 3 of the
#   License, or (at your option) any later version.
#
#   This program is distributed in the hope that it will be useful,
#   but WITHOUT ANY WARRANTY; without even the implied warranty of
#   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
#   GNU Affero General Public License for more details.
#
#   You should have received a copy of the GNU Affero General Public License
#   along with this program.  If not, see <http://www.gnu.org/licenses/>.
#
###############################################################################
from odoo import models , _
import io
import base64
import xlsxwriter

class AccountReporsXLS(models.AbstractModel):
    _name = 'report.pnl_analytic_account_report_xls.analytic_report_xls'
    _description = 'Analytic Account Record Xls'
    _inherit = 'report.report_xlsx.abstract'

    def generate_xlsx_report(self, workbook, data, lines):
        currency = False
        profit_loss =  self.env.ref('accounting_pdf_reports.account_financial_report_profitloss_toreport0').name
        if data.get('context') and data.get('context').get('active_id'):
            company = self.env['accounting.report'].browse(data.get('context').get('active_id'))
            if company:
                currency = company.company_id.currency_id.name
        format1 = workbook.add_format({'font_size': 12, 'align': 'vcenter', 'bold': True, 'num_format': '#,##0.00',})
        format2 = workbook.add_format({'font_size': 10, 'align': 'vcenter', 'num_format': '#,##0.00',})
        sheet = workbook.add_worksheet(str(data['form']['account_report_id'][1]))
        merge_format = workbook.add_format({
                                'font_size': 14,
                                'bold': 1,
                                'align': 'center',
                                'valign': 'vcenter'})
        bold = workbook.add_format({'bold': True})
        head_row = 11
        head_col = 1
        if data['form']['account_report_id'][1] == 'Estado de Resultados':
            if data['form']['debit_credit'] == 1:
                sheet.write(head_row, head_col, 'Nombre', format1)
                head_col +=1
                object_head_data = self.env['report.accounting_pdf_reports.report_financial'].get_account_lines(data['form'])
                if object_head_data:
                    for a_head in object_head_data:
                        if a_head.get('analytic_names'):
                            for analytic_head in a_head.get('analytic_names'):
                                sheet.write(head_row, head_col, analytic_head, format1)
                                head_col +=1
                sheet.write(head_row, head_col, 'Debe', format1)
                head_col +=1
                sheet.write(head_row, head_col, 'Haber', format1)
                head_col +=1
                sheet.write(head_row, head_col, 'Saldo', format1)
                head_row+=1

                if data['form']:
                    head_col_dt = 1
                    object_data = self.env['report.accounting_pdf_reports.report_financial'].get_account_lines(data['form'])
                    if object_data:
                        for a in object_data:
                            if a.get('name') != 'Estado de Resultados':
                                if int(a['level']) > 3:
                                    test_format = format2
                                    test = '    '
                                else:
                                    test_format = format1
                                    test = ''

                                if int(a['level']) == 0:
                                    head_row+=1

                                sheet.write(head_row, head_col_dt, str(test+str(a.get('name'))), test_format)
                                ana_col = head_col_dt + 1
                                if a.get('analytic_values'):
                                    ana_lst = 0
                                    for analytic in a.get('analytic_values'):
                                        sheet.write(head_row, ana_col, float(analytic), test_format)
                                        ana_lst = ana_lst + float(analytic)
                                        ana_col+=1
                                    if a.get('debit'):
                                        sheet.write(head_row, ana_col, a.get('debit'), test_format)
                                    else:
                                        sheet.write(head_row, ana_col, a.get('debit'), test_format)
                                    ana_col+=1
                                    if a.get('credit'):
                                        sheet.write(head_row, ana_col, a.get('credit'), test_format)
                                    else:
                                        sheet.write(head_row, ana_col, a.get('credit'), test_format)
                                    ana_col+=1
                                    sheet.write(head_row, ana_col, float(ana_lst), test_format)
                                    ana_col+=1
                                elif a.get('analytic_sum_values'):
                                    ana_sum_lst = 0
                                    for analytic_sum in a.get('analytic_sum_values'):
                                        sheet.write(head_row, ana_col, float(analytic_sum), test_format)
                                        ana_sum_lst = ana_sum_lst + float(analytic_sum)
                                        ana_col+=1
                                    if a.get('debit'):
                                        sheet.write(head_row, ana_col, a.get('debit'), test_format)
                                    else:
                                        sheet.write(head_row, ana_col, a.get('debit'), test_format)
                                    ana_col+=1
                                    if a.get('credit'):
                                        sheet.write(head_row, ana_col, a.get('credit'), test_format)
                                    else:
                                        sheet.write(head_row, ana_col, a.get('credit'), test_format)
                                    ana_col+=1
                                    sheet.write(head_row, ana_col, float(ana_sum_lst), test_format)
                                    ana_col+=1
                                else:
                                    sheet.write(head_row, ana_col, a.get('debit'), test_format)
                                    ana_col+=1
                                    sheet.write(head_row, ana_col, a.get('credit'), test_format)
                                    ana_col+=1
                                    sheet.write(head_row, ana_col, a.get('balance'), test_format)
                                head_row+=1

            if not data['form']['enable_filter'] and not data['form']['debit_credit']:
                sheet.write(head_row, head_col, 'Nombre', format1)
                head_col +=1
                object_head_data = self.env['report.accounting_pdf_reports.report_financial'].get_account_lines(data['form'])
                if object_head_data:
                    for a_head in object_head_data:
                        if a_head.get('analytic_names'):
                            for analytic_head in a_head.get('analytic_names'):
                                sheet.write(head_row, head_col, analytic_head, format1)
                                head_col +=1
                sheet.write(head_row, head_col, 'Saldo', format1)
                head_row+=1

                if data['form']:
                    head_col_dt = 1
                    object_data = self.env['report.accounting_pdf_reports.report_financial'].get_account_lines(data['form'])
                    if object_data:
                        for a in object_data:
                            if a.get('name') != 'Estado de Resultados':
                                if int(a['level']) > 3:
                                    test_format = format2
                                    test = '    '
                                else:
                                    test_format = format1
                                    test = ''

                                if int(a['level']) == 0:
                                    head_row+=1

                                sheet.write(head_row, head_col_dt, str(test+str(a.get('name'))), test_format)
                                ana_col = head_col_dt + 1
                                if a.get('analytic_values'):
                                    ana_lst = 0
                                    for analytic in a.get('analytic_values'):
                                        sheet.write(head_row, ana_col, float(analytic), test_format)
                                        ana_lst = ana_lst + float(analytic)
                                        ana_col+=1
                                    sheet.write(head_row, ana_col, float(ana_lst), test_format)
                                elif a.get('analytic_sum_values'):
                                    ana_sum_lst = 0
                                    for analytic_sm in a.get('analytic_sum_values'):
                                        sheet.write(head_row, ana_col, float(analytic_sm), test_format)
                                        ana_sum_lst = ana_sum_lst + float(analytic_sm)
                                        ana_col+=1
                                    sheet.write(head_row, ana_col, float(ana_sum_lst), test_format)
                                else:
                                    sheet.write(head_row, ana_col, a.get('balance'), test_format)
                                head_row+=1

            if data['form']['enable_filter'] == 1 and not data['form']['debit_credit']:
                sheet.write(head_row, head_col, 'Nombre', format1)
                head_col+=1
                object_head_data = self.env['report.accounting_pdf_reports.report_financial'].get_account_lines(data['form'])
                if object_head_data:
                    for a_head in object_head_data:
                        if a_head.get('analytic_names'):
                            for analytic_head in a_head.get('analytic_names'):
                                sheet.write(head_row, head_col, analytic_head, format1)
                                head_col +=1
                sheet.write(head_row, head_col, 'Saldo', format1)
                head_col+=1
                if object_head_data:
                    for a_head_cmp in object_head_data:
                        if a_head_cmp.get('analytic_names_cmp'):
                            for analytic_head_cmp in a_head_cmp.get('analytic_names_cmp'):
                                sheet.write(head_row, head_col, analytic_head_cmp, format1)
                                head_col +=1
                sheet.write(head_row, head_col, str(data['form']['label_filter']), format1)
                head_row+=1

                if data['form']:
                    head_col_dt = 1
                    object_data = self.env['report.accounting_pdf_reports.report_financial'].get_account_lines(data['form'])
                    if object_data:
                        for a in object_data:
                            if a.get('name') != 'Estado de Resultados':
                                if int(a['level']) > 3:
                                    test_format = format2
                                    test = '    '
                                else:
                                    test_format = format1
                                    test = ''

                                if int(a['level']) == 0:
                                    head_row+=1

                                sheet.write(head_row, head_col_dt, str(test+str(a.get('name'))), test_format)
                                ana_col = head_col_dt + 1
                                if a.get('analytic_values') or a.get('analytic_sum_values'):
                                    if a.get('analytic_values'):
                                        ana_lst = 0
                                        for analytic in a.get('analytic_values'):
                                            sheet.write(head_row, ana_col, float(analytic), test_format)
                                            ana_lst = ana_lst + float(analytic)
                                            ana_col+=1
                                        sheet.write(head_row, ana_col, float(ana_lst), test_format)
                                        ana_col+=1

                                    if a.get('analytic_sum_values'):
                                        ana_sm_lst = 0
                                        for analytic_sm in a.get('analytic_sum_values'):
                                            sheet.write(head_row, ana_col, float(analytic_sm), test_format)
                                            ana_sm_lst = ana_sm_lst + float(analytic_sm)
                                            ana_col+=1
                                        sheet.write(head_row, ana_col, float(ana_sm_lst), test_format)
                                        ana_col+=1
                                else:
                                    sheet.write(head_row, ana_col, a.get('balance'), test_format)
                                    ana_col+=1

                                if a.get('analytic_values_cmp') or a.get('analytic_sum_values_cmp'):
                                    if a.get('analytic_values_cmp'):
                                        ana_lst_cmp = 0
                                        for analytic_cmp in a.get('analytic_values_cmp'):
                                            sheet.write(head_row, ana_col, float(analytic_cmp), test_format)
                                            ana_lst_cmp = ana_lst_cmp + float(analytic_cmp)
                                            ana_col+=1
                                        sheet.write(head_row, ana_col, float(ana_lst_cmp), test_format)
                                        ana_col+=1
                                    if a.get('analytic_sum_values_cmp'):
                                        ana_lst_sum_cmp = 0
                                        for analytic_sum_cmp in a.get('analytic_sum_values_cmp'):
                                            sheet.write(head_row, ana_col, float(analytic_sum_cmp), test_format)
                                            ana_lst_sum_cmp = ana_lst_sum_cmp + float(analytic_sum_cmp)
                                            ana_col+=1
                                        sheet.write(head_row, ana_col, float(ana_lst_sum_cmp), test_format)
                                        ana_col+=1
                                else:
                                    sheet.write(head_row, ana_col, a.get('balance_cmp'), test_format)
                                head_row+=1

        elif data['form']['account_report_id'][1] == 'Balance General':
            if data['form']['debit_credit'] == 1:
                sheet.write(head_row, head_col, 'Nombre', format1)
                head_col +=1
                object_head_data = self.env['report.accounting_pdf_reports.report_financial'].get_account_lines(data['form'])
                if object_head_data:
                    for a_head in object_head_data:
                        if a_head.get('analytic_names'):
                            for analytic_head in a_head.get('analytic_names'):
                                sheet.write(head_row, head_col, analytic_head, format1)
                                head_col +=1
                sheet.write(head_row, head_col, 'Debe', format1)
                head_col +=1
                sheet.write(head_row, head_col, 'Haber', format1)
                head_col +=1
                sheet.write(head_row, head_col, 'Saldo', format1)
                head_row+=1

                if data['form']:
                    head_col_dt = 1
                    object_data = self.env['report.accounting_pdf_reports.report_financial'].get_account_lines(data['form'])
                    if object_data:
                        credit_lst = []
                        debit_lst = []
                        bln_lst = []
                        for a in object_data:
                            if a.get('name') != 'Balance General':
                                if int(a['level']) > 3:
                                    test_format = format2
                                    test = '    '
                                else:
                                    test_format = format1
                                    test = ''

                                if int(a['level']) == 0 or int(a['level']) == 1:
                                    head_row+=1

                                sheet.write(head_row, head_col_dt, str(test+str(a.get('name'))), test_format)
                                ana_col = head_col_dt + 1
                                if a.get('analytic_values'):
                                    ana_lst = 0
                                    for analytic in a.get('analytic_values'):
                                        sheet.write(head_row, ana_col, float(analytic), test_format)
                                        ana_lst = ana_lst + float(analytic)
                                        ana_col+=1
                                    if a.get('debit'):
                                        sheet.write(head_row, ana_col, a.get('debit'), test_format)
                                    else:
                                        sheet.write(head_row, ana_col, float(0.00), test_format)
                                    ana_col+=1
                                    if a.get('credit'):
                                        sheet.write(head_row, ana_col, a.get('credit'), test_format)
                                    else:
                                        sheet.write(head_row, ana_col, float(0.00), test_format)
                                    ana_col+=1
                                    sheet.write(head_row, ana_col, float(ana_lst), test_format)
                                    ana_col+=1

                                elif a.get('analytic_sum_values'):
                                    ana_sum_lst = 0
                                    for analytic_sum in a.get('analytic_sum_values'):
                                        sheet.write(head_row, ana_col, float(analytic_sum), test_format)
                                        ana_sum_lst = ana_sum_lst + float(analytic_sum)
                                        ana_col+=1
                                    if a.get('debit'):
                                        sheet.write(head_row, ana_col, a.get('debit'), test_format)
                                        if a.get('account_type') == 'account_type':
                                            debit_lst.append(a.get('debit'))
                                    else:
                                        sheet.write(head_row, ana_col, float(0.00), test_format)
                                    ana_col+=1
                                    if a.get('credit'):
                                        sheet.write(head_row, ana_col, a.get('credit'), test_format)
                                        if a.get('account_type') == 'account_type':
                                            credit_lst.append(a.get('credit'))
                                    else:
                                        sheet.write(head_row, ana_col, float(0.00), test_format)
                                    ana_col+=1
                                    if a.get('account_type') == 'account_type':
                                        bln_lst.append(ana_sum_lst)
                                    sheet.write(head_row, ana_col, float(ana_sum_lst), test_format)
                                    ana_col+=1

                                elif a.get('analytic_pnl_value'):
                                    if a.get('name') == profit_loss:
                                        for analytic_pnl in a.get('analytic_pnl_value'):
                                            sheet.write(head_row, ana_col, float(analytic_pnl), test_format)
                                            ana_col += 1
                                        if debit_lst:
                                            deb = float(abs(debit_lst[1])-abs(debit_lst[0]))
                                            sheet.write(head_row, ana_col, deb, test_format)
                                            ana_col += 1
                                        else:
                                            sheet.write(head_row, ana_col, float(sum(debit_lst)), test_format)
                                            ana_col += 1
                                        if credit_lst:
                                            crd = float(abs(credit_lst[1]) - abs(credit_lst[0]))
                                            sheet.write(head_row, ana_col, crd, test_format)
                                            ana_col += 1
                                        else:
                                            sheet.write(head_row, ana_col, float(sum(credit_lst)), test_format)
                                            ana_col += 1
                                        if bln_lst:
                                            bnl = float(abs(bln_lst[1]) - abs(bln_lst[0]))
                                            sheet.write(head_row, ana_col, bnl, test_format)
                                            ana_col += 1
                                        else:
                                            sheet.write(head_row, ana_col, float(sum(bln_lst)), test_format)
                                else:
                                    sheet.write(head_row, ana_col, a.get('debit'), test_format)
                                    ana_col+=1
                                    sheet.write(head_row, ana_col, a.get('credit'), test_format)
                                    ana_col+=1
                                    sheet.write(head_row, ana_col, a.get('balance'), test_format)
                                head_row+=1

            if not data['form']['enable_filter'] and not data['form']['debit_credit']:
                sheet.write(head_row, head_col, 'Nombre', format1)
                head_col +=1
                object_head_data = self.env['report.accounting_pdf_reports.report_financial'].get_account_lines(data['form'])
                if object_head_data:
                    for a_head in object_head_data:
                        if a_head.get('analytic_names'):
                            for analytic_head in a_head.get('analytic_names'):
                                sheet.write(head_row, head_col, analytic_head, format1)
                                head_col +=1
                sheet.write(head_row, head_col, 'Saldo', format1)
                head_row+=1

                if data['form']:
                    head_col_dt = 1
                    object_data = self.env['report.accounting_pdf_reports.report_financial'].get_account_lines(data['form'])
                    if object_data:
                        tt_lst = []
                        for a in object_data:
                            if a.get('name') != 'Balance General':
                                if int(a['level']) > 3:
                                    test_format = format2
                                    test = '    '
                                else:
                                    test_format = format1
                                    test = ''

                                if int(a['level']) == 0 or int(a['level']) == 1:
                                    head_row+=1
                                sheet.write(head_row, head_col_dt, str(test+str(a.get('name'))), test_format)
                                ana_col = head_col_dt + 1
                                if a.get('analytic_values'):
                                    ana_lst = 0
                                    for analytic in a.get('analytic_values'):
                                        sheet.write(head_row, ana_col, float(analytic), test_format)
                                        ana_lst = ana_lst + float(analytic)
                                        ana_col+=1
                                    sheet.write(head_row, ana_col, float(ana_lst), test_format)
                                elif a.get('analytic_sum_values'):
                                    ana_sum_lst = 0
                                    for analytic_sm in a.get('analytic_sum_values'):
                                        sheet.write(head_row, ana_col, float(analytic_sm), test_format)
                                        ana_sum_lst = ana_sum_lst + float(analytic_sm)
                                        ana_col+=1
                                    if a.get('account_type') == 'account_type':
                                        tt_lst.append(ana_sum_lst)
                                    sheet.write(head_row, ana_col, float(ana_sum_lst), test_format)
                                elif a.get('analytic_pnl_value'):
                                    if a.get('name') == profit_loss:
                                        for analytic_pnl in a.get('analytic_pnl_value'):
                                            sheet.write(head_row, ana_col, float(analytic_pnl), test_format)
                                            ana_col += 1
                                        if tt_lst:
                                            if len(tt_lst)>1:
                                                ttl = float(abs(tt_lst[1]) - abs(tt_lst[0]))
                                                sheet.write(head_row, ana_col, ttl, test_format)
                                                ana_col += 1
                                            else:
                                                sheet.write(head_row, ana_col, float(sum(tt_lst)), test_format)
                                        else:
                                            sheet.write(head_row, ana_col, float(sum(tt_lst)), test_format)
                                else:
                                    sheet.write(head_row, ana_col, a.get('balance'), test_format)
                                head_row+=1

            if data['form']['enable_filter'] == 1 and not data['form']['debit_credit']:
                sheet.write(head_row, head_col, 'Nombre', format1)
                head_col+=1
                object_head_data = self.env['report.accounting_pdf_reports.report_financial'].get_account_lines(data['form'])
                if object_head_data:
                    for a_head in object_head_data:
                        if a_head.get('analytic_names'):
                            for analytic_head in a_head.get('analytic_names'):
                                sheet.write(head_row, head_col, analytic_head, format1)
                                head_col +=1
                sheet.write(head_row, head_col, 'Balance', format1)
                head_col+=1
                if object_head_data:
                    for a_head_cmp in object_head_data:
                        if a_head_cmp.get('analytic_names_cmp'):
                            for analytic_head_cmp in a_head_cmp.get('analytic_names_cmp'):
                                sheet.write(head_row, head_col, analytic_head_cmp, format1)
                                head_col +=1
                sheet.write(head_row, head_col, str(data['form']['label_filter']), format1)
                head_row+=1

                if data['form']:
                    head_col_dt = 1
                    object_data = self.env['report.accounting_pdf_reports.report_financial'].get_account_lines(data['form'])
                    if object_data:
                        enb_lst = []
                        enb_lst_cmp = []
                        for a in object_data:
                            if a.get('name') != 'Balance General':
                                if int(a['level']) > 3:
                                    test_format = format2
                                    test = '    '
                                else:
                                    test_format = format1
                                    test = ''

                                if int(a['level']) == 0 or int(a['level']) == 1:
                                    head_row+=1

                                sheet.write(head_row, head_col_dt, str(test+str(a.get('name'))), test_format)
                                ana_col = head_col_dt + 1
                                if a.get('analytic_values') or a.get('analytic_sum_values'):
                                    if a.get('analytic_values'):
                                        ana_lst = 0
                                        for analytic in a.get('analytic_values'):
                                            sheet.write(head_row, ana_col, float(analytic), test_format)
                                            ana_lst = ana_lst + float(analytic)
                                            ana_col+=1
                                        sheet.write(head_row, ana_col, float(ana_lst), test_format)
                                        ana_col+=1

                                    if a.get('analytic_sum_values'):
                                        ana_sm_lst = 0
                                        for analytic_sum in a.get('analytic_sum_values'):
                                            sheet.write(head_row, ana_col, float(analytic_sum), test_format)
                                            ana_sm_lst = ana_sm_lst + float(analytic_sum)
                                            ana_col+=1
                                        sheet.write(head_row, ana_col, float(ana_sm_lst), test_format)
                                        ana_col+=1
                                        if a.get('account_type') == 'account_type':
                                            enb_lst.append(ana_sm_lst)
                                elif a.get('analytic_pnl_value'):
                                    if a.get('name') == profit_loss:
                                        for analytic_pnl in a.get('analytic_pnl_value'):
                                            sheet.write(head_row, ana_col, float(analytic_pnl), test_format)
                                            ana_col += 1
                                        if len(enb_lst) > 1:
                                            bnl = float(abs(enb_lst[1]) - abs(enb_lst[0]))
                                            sheet.write(head_row, ana_col, bnl, test_format)
                                            ana_col += 1
                                        else:
                                            sheet.write(head_row, ana_col, float(sum(enb_lst)), test_format)

                                else:
                                    sheet.write(head_row, ana_col, a.get('balance'), test_format)
                                    ana_col+=1
                                if a.get('analytic_values_cmp') or a.get('analytic_sum_values_cmp'):
                                    if a.get('analytic_values_cmp'):
                                        ana_lst_cmp = 0
                                        for analytic_cmp in a.get('analytic_values_cmp'):
                                            sheet.write(head_row, ana_col, float(analytic_cmp), test_format)
                                            ana_lst_cmp = ana_lst_cmp + float(analytic_cmp)
                                            ana_col+=1
                                        sheet.write(head_row, ana_col, float(ana_lst_cmp), test_format)
                                        ana_col+=1
                                    if a.get('analytic_sum_values_cmp'):
                                        ana_lst_sum_cmp = 0
                                        for analytic_sum_cmp in a.get('analytic_sum_values_cmp'):
                                            sheet.write(head_row, ana_col, float(analytic_sum_cmp), test_format)
                                            ana_lst_sum_cmp = ana_lst_sum_cmp + float(analytic_sum_cmp)
                                            ana_col+=1
                                        sheet.write(head_row, ana_col, float(ana_lst_sum_cmp), test_format)
                                        ana_col+=1
                                        if a.get('account_type') == 'account_type':
                                            enb_lst_cmp.append(ana_lst_sum_cmp)
                                elif a.get('analytic_pnl_value_cmp'):
                                    if a.get('name') == profit_loss:
                                        for analytic_pnl in a.get('analytic_pnl_value_cmp'):
                                            sheet.write(head_row, ana_col, float(analytic_pnl), test_format)
                                            ana_col += 1
                                        if len(enb_lst_cmp) > 1:
                                            bnl = float(abs(enb_lst_cmp[1]) - abs(enb_lst_cmp[0]))
                                            sheet.write(head_row, ana_col, bnl, test_format)
                                            ana_col += 1
                                        else:
                                            sheet.write(head_row, ana_col, float(sum(enb_lst_cmp)), test_format)
                                else:
                                    sheet.write(head_row, ana_col, a.get('balance_cmp'), test_format)
                                head_row+=1

# ************************************************* Header ***************************************************

        for i in range(1,head_col+1):
            if i == 1:
                width = 30
            else:
                width = 20
            sheet.set_column(i, i, width)

        if data['form']:
            sheet.merge_range(0,0,4,head_col+1, str(data['form']['account_report_id'][1]), merge_format)
            if data['form']['target_move'] == 'all':
                sheet.merge_range('A6:B7', '', format1)
                sheet.write_rich_string('A6', bold,'Movimientos objetivo : ','Todos los apuntes',format1)
            elif data['form']['target_move'] == 'posted':
                sheet.merge_range('A6:B7', '', format1)
                sheet.write_rich_string('A6', bold,'Movimientos objetivo : ','Todos los apuntes publicados',format1)

            sheet.merge_range(5,2,6,head_col+1, "", format1)
            sheet.write_rich_string(5,2, bold,'Moneda : ',currency,format1)

            sheet.merge_range(7,0,8,head_col+1, '', format1)
            sheet.write_rich_string(7,0, bold,'Fecha del : ',data['form']['date_from'], bold,' | ',bold,'Al : ',data['form']['date_to'],format1)


            