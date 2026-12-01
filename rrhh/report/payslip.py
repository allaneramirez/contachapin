# -*- coding: utf-8 -*-

from odoo import models


class hr_payslip(models.Model):
    _inherit = 'hr.payslip'

    def get_payslip_data(self, flag=None):
        result = {'income': [], 'income_total': 0.0,
                  'expense': [], 'expense_total': 0.0,
                  'net_total': 0.0,}
        for line in self.line_ids:
            code = line.salary_rule_id.category_id.code
            if code in ['BASIC', 'ALW', 'COMP']:
                result['income'].append(line)
                result['income_total'] += line.total
            if code in ['DED']:
                result['expense'].append(line)
                result['expense_total'] += line.total
            if code in ['NET']:
                result['net_total'] = line.total
        if flag:
            return result
        total_inc_line = len(result['income'])
        total_exp_line = len(result['expense'])
        total_line = max([total_inc_line, total_exp_line])
        
        final = []
        line_obj = self.env['hr.payslip.line']
        for i in range(total_line):
            tmp = {'income': line_obj,
                   'expense': line_obj}
            if total_inc_line > i:
                tmp['income'] = result['income'][i]
            if total_exp_line > i:
                tmp['expense'] = result['expense'][i]
            final.append(tmp)
        return final

    def get_input_related_line(self, lineid):
        input_amount = ""
        if lineid:
            line_calc_str = lineid.amount_python_compute or ''
            inputs_i = line_calc_str.find('inputs')
            amount_i = line_calc_str.find('amount')
            if inputs_i and amount_i:
                split_lst = line_calc_str[inputs_i:amount_i].split('.')
                if split_lst and len(split_lst) > 1:
                    code = split_lst[1]
                    input_line_ids = self.input_line_ids.filtered(lambda l: l.code == code)
                    if input_line_ids:
                        input_amount = input_line_ids[-1].amount
        return input_amount

    def action_print_exetic_payslip(self):
        return self.env.ref('rrhh.custom_payslip_report').report_action(self)

# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
