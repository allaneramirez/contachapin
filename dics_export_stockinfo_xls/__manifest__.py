{
    'name': 'DICS Export StockInfo XLS',
    'version': '14.0.3',
    'license': 'OPL-1',
    'author': 'DataInteger Consultancy Services LLP',
    'description': "DICS Export StockInfo XLS",
    'license': 'OPL-1',
    'company': 'DataInteger Consulting Services',
    'website': 'https://www.datainteger.com',
    'depends': [
        'account',
        'report_xlsx',
        'om_account_accountant',

    ],
    'data': [
        'security/ir.model.access.csv',
        'views/daily_invoice_target_view.xml',
        'views/yearly_invoice_target_view.xml',
        'views/monthly_invoice_target_view.xml',
        'views/weekly_invoice_target_view.xml',
        'wizard/export_xlsx_wizard_view.xml',
    ],

    'installable': True,
    'auto_install': False,
    'assets': {

    }
}
