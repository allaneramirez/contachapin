{
    'name': 'Purchase Analysis Report',
    'version': '14.0.0.5',
    'license': 'OPL-1',
    'author': 'DataInteger Consultancy Services LLP',
    'description': "Purchase Analysis Report",
    'company': 'DataInteger Consulting Services',
    'website': 'https://www.datainteger.com',
    'depends': [
        'sale_management',
        'purchase',
        'stock',
        'mrp',
        'report_xlsx',
    ],
    'data': [
        'security/ir.model.access.csv',
        'reports/report.xml',
        'wizard/purchase_analysis_wizard.xml',
    ],
    'installable': True,
    'auto_install': False,
    'assets': {
    }
}
