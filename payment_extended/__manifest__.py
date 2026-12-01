# -*- coding: utf-8 -*-
{
    'name': "Payment Extended",

    'summary': """ Mejoras al pago, contraseña de pago y reporte de cheque voucher """,

    'description': """
         Mejoras al pago, contraseña de pago y reporte de cheque voucher
    """,

    'author': "Exetic Soluciona",
    'website': "https://www.exeticsoluciona.com",

    'category': 'Uncategorized',
    'version': '0.2',

    'depends': ['account','fel_gt', 'l10n_gt_extra'],

    'data': [
        'views/payment_view.xml',
        'views/reporte_contrasenia.xml',
        'views/reporte_payment1.xml',
        'views/reporte_payment2.xml',
        'views/reporte_payment3.xml',
        'views/reporte_payment4.xml',
        'views/reporte_payment5.xml',
        'views/reporte_payment6.xml',
        'views/reporte_payment7.xml',
        'views/reporte_payment8.xml',
        'views/report.xml',
    ],
}
