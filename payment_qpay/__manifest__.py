# -*- coding: utf-8 -*-

{
    'name': 'QpayPro Payment Acquirer',
    'category': 'Hidden',
    'summary': 'Payment Acquirer: QpayPro Implementation',
    'version': '1.0',
    'description': """QpayPro Payment Acquirer""",
    'author': 'Exetic Soluciona',
    'depends': ['payment'],
    'data': [
        'views/payment_views.xml',
        'views/payment_qpay_templates.xml',
        'data/payment_acquirer_data.xml',
    ],
    'installable': True,
}
