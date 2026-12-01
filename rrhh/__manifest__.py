# -*- coding: utf-8 -*-
{
    'name': "RRHH",

    'summary': """ Planilla y Recursos Humanos para Guatemala por Exetic Soluciona
               """,

    'description': """
        Nominas Guatemala Odoo 13
    """,

    'author': "Allan Ramirez, Janbaz Aga",
    'maintener':"Allan Ramirez, Janbaz Aga",
    'website': "https://www.exeticsoluciona.com",

    'category': 'Human Resources',
    'version': '0.31',

    'depends': ['base', 'hr', 'hr_contract','hr_payroll', 'hr_payroll_account'],

    'data': [
        'data/rrhh_data.xml',
        'data/paperformat.xml',
        'data/hr_contract_sequence.xml',
        'views/hr_views.xml',
        'views/hr_salary_rule.xml',
        'views/hr_contract_views.xml',
        'views/hr_payroll_views.xml',
        'views/planilla_views.xml',
        'views/res_company_views.xml',
        'views/report.xml',
	'security/payslip_cancel_security.xml',
        'wizard/planilla_pdf.xml',
        'wizard/planilla.xml',
        'views/libro_salarios.xml',
        'views/hr_work_entry_views.xml',
        'wizard/rrhh_libro_salarios_view.xml',
        'wizard/rrhh_informe_empleador_view.xml',
        'wizard/igss.xml',
        'security/ir.model.access.csv',
        'views/report_custom_payslip_temp.xml',
        'views/emp_payslip_payment_view.xml',
        'views/hr_payslip_view.xml',
        'views/loan_data.xml',
        'views/loan_type_view.xml',
        'views/loan_application_view.xml',
        'views/loan_calc_view.xml',
        'views/loan_setting_view.xml',
        'views/wizard_loan_reject_view.xml',
        'views/report_loan_summary.xml',
        'views/mail_template_view.xml',
        'views/report_loan_contract.xml',
        'views/loan_prepayment_view.xml',
        'views/loan_advance_payment_view.xml',
        'views/loan_adjustment_view.xml',
    ],
}
