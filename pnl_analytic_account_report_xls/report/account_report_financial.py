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
from ast import If
from tkinter.tix import Form
import weakref
from odoo import api, models, _
import datetime
from collections import Counter, OrderedDict
from odoo.exceptions import UserError, ValidationError

class ReportFinancial(models.AbstractModel):
    _inherit = 'report.accounting_pdf_reports.report_financial'

    def get_account_lines(self, data):
        res = super(ReportFinancial, self).get_account_lines(data)
        account_report = self.env['account.financial.report'].search([('id', '=', data['account_report_id'][0])])
        child_reports = account_report._get_children_by_order()
        profit_loss =  self.env.ref('accounting_pdf_reports.account_financial_report_profitloss_toreport0').name
        chart_name_type_dict={}
        for rec in child_reports:
            for ac in rec.account_type_ids:
                if rec.name not in chart_name_type_dict:
                    chart_name_type_dict.update({rec.name:[ac.name]})
                else:
                    chart_name_type_dict[rec.name].append(ac.name)
        chart_name_dict = {}
        chart_accs = self.env['account.account'].sudo().search([])
        if chart_accs:
            for account in chart_accs:
                if account.user_type_id.name not in chart_name_dict:
                    chart_name_dict.update({account.user_type_id.name:[str(account.code)+' '+account.name]})
                else:
                    chart_name_dict[account.user_type_id.name].append(str(account.code)+' '+account.name)
        if data['enable_filter'] and data['filter_cmp'] == 'filter_no':
            raise ValidationError(_('Please select comparison filter as Date!'))
        lst = []
        cmp_lst = []
        try :
            for analytic in data['analytic_account_ids']:
                analytic_id = self.env['account.analytic.account'].browse(int(analytic))
                move_line_id = self.env['account.move.line'].sudo().search(
                    [('analytic_account_id', '=', analytic_id.id)])

                if data['enable_filter'] and data['filter_cmp'] == 'filter_date':
                    for line in move_line_id:
                        if line.credit or line.debit:
                            date_from_cmp = datetime.datetime.strptime(data['date_from_cmp'], '%Y-%m-%d')
                            date_to_cmp = datetime.datetime.strptime(data['date_to_cmp'], '%Y-%m-%d')
                            move_date = datetime.datetime.strptime(str(line.date), '%Y-%m-%d')
                            if date_from_cmp <= move_date and move_date <= date_to_cmp:
                                if line.credit:
                                    if line not in cmp_lst:
                                        cmp_lst.append(line)

                if data['analytic_account_ids']:
                    for line in move_line_id:
                        if line.credit or line.debit:
                            date_from = datetime.datetime.strptime(data['date_from'], '%Y-%m-%d')
                            date_to = datetime.datetime.strptime(data['date_to'], '%Y-%m-%d')
                            move_date = datetime.datetime.strptime(str(line.date), '%Y-%m-%d')
                            if date_from <= move_date and move_date <= date_to:
                                if line.credit or line.debit:
                                    if line not in lst:
                                        lst.append(line)

            ana_names = []
            for ana in data['analytic_account_ids']:
                if ana:
                    acc_id = self.env['account.analytic.account'].sudo().search([('id', '=', int(ana))])
                    ana_names.append(acc_id.name)
            pnl_dict_cmp = {}
            mn_dict_cmp = {}
            mn_dict_cmp_final = {}
            sm_dict_cmp_final = {}
            mn_credit_dict_cmp = {}
            res[0].update({'analytic_names_cmp':sorted(ana_names)})
            if data['enable_filter'] and data['filter_cmp'] == 'filter_date':
                for chart in chart_name_dict:
                    for r in res:
                        if r.get('name') in chart_name_dict[chart]:
                            ls_dict_cmp = {}
                            credit_list_cmp = []
                            debit_list_cmp = []
                            for move_id in cmp_lst:
                                if str(move_id.account_id.code + ' ' + move_id.account_id.name) == r.get('name') and move_id.credit:
                                    date_from_cmp = datetime.datetime.strptime(data['date_from_cmp'], '%Y-%m-%d')
                                    date_to_cmp = datetime.datetime.strptime(data['date_to_cmp'], '%Y-%m-%d')
                                    move_date = datetime.datetime.strptime(str(move_id.date), '%Y-%m-%d')
                                    if date_from_cmp <= move_date and move_date <= date_to_cmp:
                                        if move_id.analytic_account_id.name not in ls_dict_cmp:
                                            ana_vals = abs(float(move_id.debit-move_id.credit))*abs(float(account_report.sign))
                                            ls_dict_cmp.update({move_id.analytic_account_id.name:ana_vals})
                                        else:
                                            ana_vals_fl = abs(float(move_id.debit-move_id.credit))*abs(float(account_report.sign))
                                            ls_dict_cmp[move_id.analytic_account_id.name] = ls_dict_cmp[move_id.analytic_account_id.name] + ana_vals_fl
                                        credit_list_cmp.append(move_id.credit)

                            if r.get('name') not in mn_dict_cmp:
                                mn_dict_cmp.update({r.get('name'):[ls_dict_cmp]})
                                mn_credit_dict_cmp.update({r.get('name'):credit_list_cmp})
                            else:
                                mn_dict_cmp[r.get('name')].append(ls_dict_cmp)
                                mn_credit_dict_cmp[r.get('name')].append(credit_list_cmp)

                if mn_dict_cmp:
                    for main in mn_dict_cmp:
                        for r_line in res:
                            if r_line.get('name') == main:
                                for main_lst in mn_dict_cmp[main]:
                                    main_lst_keys = main_lst.keys()
                                    for ana in sorted(ana_names):
                                        if ana not in main_lst_keys:
                                            main_lst.update({ana: 0.00})
                                sorted_dict = OrderedDict(sorted(main_lst.items(), key=lambda t: t[0]))
                                r_line.update({'analytic_values_cmp':sorted_dict.values()})

                    for chart_mn in chart_name_dict:
                        total_sum = 0
                        ls_dict_final = {}
                        for main_mn in mn_dict_cmp:
                            if main_mn in chart_name_dict[chart_mn]:
                                for ls_data in mn_dict_cmp[main_mn]:
                                    for ls_dt in ls_data:
                                        if ls_dt not in ls_dict_final:
                                            ls_dict_final.update({ls_dt:ls_data[ls_dt]})
                                        else:
                                            ls_dict_final[ls_dt] += ls_data[ls_dt]
                        mn_dict_cmp_final.update({chart_mn:ls_dict_final})

                if mn_dict_cmp_final:
                    for report_val in chart_name_type_dict:
                        sm_cmp_dict_final = {}
                        for mn_final in mn_dict_cmp_final:
                            if mn_final in chart_name_type_dict[report_val]:
                                for ls_final in mn_dict_cmp_final[mn_final]:
                                    if ls_final not in sm_cmp_dict_final:
                                        sm_cmp_dict_final.update({ls_final:mn_dict_cmp_final[mn_final][ls_final]})
                                    else:
                                        sm_cmp_dict_final[ls_final] += mn_dict_cmp_final[mn_final][ls_final]
                        sort_dt = OrderedDict(sorted(sm_cmp_dict_final.items(), key=lambda t: t[0]))
                        sm_dict_cmp_final.update({report_val:sort_dt})

                if sm_dict_cmp_final:
                    for bal_ls in sm_dict_cmp_final:
                        for r_line_ls in res:
                            if r_line_ls.get('name') == bal_ls:
                                r_line_ls.update({'analytic_sum_values_cmp':sm_dict_cmp_final[bal_ls].values()})

                for bal in sm_dict_cmp_final:
                    id_tr = True
                    for vals in sm_dict_cmp_final[bal]:
                        if pnl_dict_cmp and vals in pnl_dict_cmp:
                            pnl_dict_cmp.update({vals: (abs(sm_dict_cmp_final[bal][vals]) - abs(pnl_dict_cmp[vals])*abs(float(account_report.sign)))})
                            id_tr = False
                        if id_tr:
                            pnl_dict_cmp.update({vals: (abs(sm_dict_cmp_final[bal][vals])*abs(float(account_report.sign)))})


            mn_dict = {}
            sm_dict = {}
            mn_dict_final = {}
            mn_credit_dict = {}
            mn_debit_dict_ls = {}
            res[0].update({'analytic_names':sorted(ana_names)})
            if data['analytic_account_ids']:
                for chart in chart_name_dict:
                    for r in res:
                        if r.get('name') in chart_name_dict[chart]:
                            ls_dict = {}
                            credit_list = []
                            debit_list = []
                            for move_id in lst:
                                if str(move_id.account_id.code + ' ' + move_id.account_id.name) == r.get('name'):
                                    if move_id.credit:
                                        date_from = datetime.datetime.strptime(data['date_from'], '%Y-%m-%d')
                                        date_to = datetime.datetime.strptime(data['date_to'], '%Y-%m-%d')
                                        move_date = datetime.datetime.strptime(str(move_id.date), '%Y-%m-%d')
                                        if date_from <= move_date and move_date <= date_to and move_id.credit:
                                            if move_id.analytic_account_id.name not in ls_dict:
                                                ana_vals = abs(float(move_id.debit-move_id.credit))*abs(float(account_report.sign))
                                                ls_dict.update({move_id.analytic_account_id.name:ana_vals})
                                            else:
                                                ana_vals_fl = abs(float(move_id.debit-move_id.credit))*abs(float(account_report.sign))
                                                ls_dict[move_id.analytic_account_id.name] = ls_dict[move_id.analytic_account_id.name] + ana_vals_fl
                                            credit_list.append(move_id.credit)

                                    elif move_id.debit:
                                        date_from = datetime.datetime.strptime(data['date_from'], '%Y-%m-%d')
                                        date_to = datetime.datetime.strptime(data['date_to'], '%Y-%m-%d')
                                        move_date = datetime.datetime.strptime(str(move_id.date), '%Y-%m-%d')
                                        if date_from <= move_date and move_date <= date_to and move_id.debit:
                                            if move_id.analytic_account_id.name not in ls_dict:
                                                ana_vals = abs(float(move_id.debit-move_id.credit))*abs(float(account_report.sign))
                                                ls_dict.update({move_id.analytic_account_id.name:ana_vals})
                                            else:
                                                ana_vals_fl = abs(float(move_id.debit-move_id.credit))*abs(float(account_report.sign))
                                                ls_dict[move_id.analytic_account_id.name] = ls_dict[move_id.analytic_account_id.name] - ana_vals_fl
                                            debit_list.append(move_id.debit)
                            if r.get('name') not in mn_dict:
                                mn_dict.update({r.get('name'):[ls_dict]})
                                mn_credit_dict.update({r.get('name'):credit_list})
                                mn_debit_dict_ls.update({r.get('name'):debit_list})
                            else:
                                mn_dict[r.get('name')].append(ls_dict)
                                mn_credit_dict[r.get('name')].append(credit_list)
                                mn_debit_dict_ls[r.get('name')].append(debit_list)
            if mn_dict:
                for main in mn_dict:
                    for r_line in res:
                        if r_line.get('name') == main:
                            for main_lst in mn_dict[main]:
                                main_lst_keys = main_lst.keys()
                                for ana in sorted(ana_names):
                                    if ana not in main_lst_keys:
                                        main_lst.update({ana: 0.00})
                            sorted_dict = OrderedDict(sorted(main_lst.items(), key=lambda t: t[0]))
                            r_line.update({'analytic_values':sorted_dict.values()})

                for chart_mn in chart_name_dict:
                    total_sum = 0
                    ls_dict_final = {}
                    for main_mn in mn_dict:
                        if main_mn in chart_name_dict[chart_mn]:
                            for ls_data in mn_dict[main_mn]:
                                for ls_dt in ls_data:
                                    if ls_dt not in ls_dict_final:
                                        ls_dict_final.update({ls_dt:ls_data[ls_dt]})
                                    else:
                                        ls_dict_final[ls_dt] += ls_data[ls_dt]
                    mn_dict_final.update({chart_mn:ls_dict_final})
            if mn_dict_final:
                # child_reports.search(['name'])
                for report_val in chart_name_type_dict:
                    child = child_reports.search([('name','=',report_val)],limit=1)
                    sm_dict_final = {}
                    pnl_final = {}
                    for mn_final in mn_dict_final:
                        if mn_final in chart_name_type_dict[report_val]:
                            for ls_final in mn_dict_final[mn_final]:
                                if ls_final not in sm_dict_final:
                                    sm_dict_final.update({ls_final:abs(mn_dict_final[mn_final][ls_final] * abs(float(child.sign)))})
                                else:
                                    sm_dict_final[ls_final] += abs(mn_dict_final[mn_final][ls_final] * abs(float(child.sign)))
                    sort_dt = OrderedDict(sorted(sm_dict_final.items(), key=lambda t: t[0]))
                    sm_dict.update({report_val:sort_dt})

            if sm_dict:
                for bal_ls in sm_dict:
                    for r_line_ls in res:
                        if r_line_ls.get('name') == bal_ls:
                            r_line_ls.update({'analytic_sum_values':sm_dict[bal_ls].values()})

            pnl_dict = {}
            for bal in sm_dict:
                id_tr = True
                for vals in sm_dict[bal]:
                    if pnl_dict and vals in pnl_dict:
                        pnl_dict.update({vals:abs(sm_dict[bal][vals]) - abs(pnl_dict[vals])})
                        id_tr = False
                    if id_tr:
                        pnl_dict.update({vals: sm_dict[bal][vals]})


            if mn_credit_dict:
                for main_cred in mn_credit_dict:
                    for r_line in res:
                        if r_line.get('name') == main_cred:
                            if data['debit_credit'] and r_line.get('credit'):
                                r_line['credit'] = sum(mn_credit_dict[main_cred])

            if mn_debit_dict_ls:
                for main_debit in mn_debit_dict_ls:
                    for r_line in res:
                        if r_line.get('name') == main_debit:
                            if data['debit_credit'] and r_line.get('debit'):
                                r_line['debit'] = sum(mn_debit_dict_ls[main_debit])

            main_debit_ls = {}
            main_credit_ls = {}
            for report_val in chart_name_type_dict:
                sum_debit = 0
                sum_credit = 0
                for chart_mn in chart_name_dict:
                    if chart_mn in chart_name_type_dict[report_val]:
                        for r_ln in res:
                            if r_ln.get('name') in chart_name_dict[chart_mn]:
                                if data['debit_credit'] and r_ln.get('debit') or r_ln.get('credit'):
                                    sum_debit += r_ln.get('debit')
                                    sum_credit += r_ln.get('credit')
                main_debit_ls.update({report_val:sum_debit})
                main_credit_ls.update({report_val:sum_credit})

            if main_debit_ls:
                for main_sum_debit in main_debit_ls:
                    for r_lines in res:
                        if r_lines.get('name') == main_sum_debit:
                            if data['debit_credit'] and r_lines.get('debit'):
                                r_lines['debit'] = main_debit_ls[main_sum_debit]

            if main_credit_ls:
                for main_sum_credit in main_credit_ls:
                    for r_lines in res:
                        if r_lines.get('name') == main_sum_credit:
                            if data['debit_credit'] and r_lines.get('credit'):
                                r_lines['credit'] = main_credit_ls[main_sum_credit]

            if pnl_dict:
                pnl_ls = []
                for bal_ls in pnl_dict:
                    pnl_ls.append(pnl_dict[bal_ls])
                for r_line in res:
                    if r_line.get('name') == profit_loss:
                        r_line.update({'analytic_pnl_value': pnl_ls})

            if pnl_dict_cmp:
                pnl_ls_cmp = []
                for bal_ls in pnl_dict_cmp:
                    pnl_ls_cmp.append(pnl_dict_cmp[bal_ls])
                for r_line in res:
                    if r_line.get('name') == profit_loss:
                        r_line.update({'analytic_pnl_value_cmp': pnl_ls_cmp})

            return res
        except:
            return res


            