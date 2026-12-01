from odoo import fields,models,api
from datetime import datetime,date

class ContractDeductions(models.Model):
    _name = 'discount.deduction'

    code = fields.Char(string='Code')
    name = fields.Char(string="Name")
    monthly_amount = fields.Float(string="Monthly Amount")
    valid_until = fields.Date(string="Valid Until")
    payment_start_day = fields.Integer('Payment Start Day', default=28)
    contract_id = fields.Many2one('hr.contract',string="Valid Until")
    rule_id = fields.Many2one('hr.salary.rule',string="HR Salary Rule")

class HrContract(models.Model):
    _inherit = 'hr.contract'

    contract_deduction_ids = fields.One2many('discount.deduction','contract_id',string="Simple Deductions")

class HrPayroll(models.Model):
    _inherit = 'hr.payslip'

    def _get_base_local_dict(self):
        res = super()._get_base_local_dict()
        res.update({
            'compute_contract_deduction_discount' : compute_contract_deduction_discount
        })
        return res

def compute_contract_deduction_discount(contract,payslip, categories, worked_days, inputs,code):
    discount = 0.0
    for deduct in contract.contract_deduction_ids:
        if deduct.rule_id and deduct.rule_id.code == code:
            if payslip.date_from.day <= deduct.payment_start_day and payslip.date_to.day >= deduct.payment_start_day and deduct.valid_until:
                if payslip.date_from <= deduct.valid_until and payslip.date_to <= deduct.valid_until:
                    discount += deduct.monthly_amount
                else:
                    discount += 0.0
    return -discount
