# -*- encoding: utf-8 -*-

{
    'name' : 'Conciliación Bancaria',
    'version' : '5.1',
    'category': 'Custom',
    'description': 'Manejo de conciliación bancaria',
    'author': 'Exetic Soluciona',
    'website': 'https://exeticsoluciona.com/',
    'depends' : [ 'account','l10n_gt_extra'],
    'data' : [
        'views/report_paperformat_data.xml',
        'views/account_views.xml',
        'views/account_move_line.xml',
        'views/report.xml',
        'views/reporte_banco.xml',
        'views/reporte_banco_resumido.xml',
        'views/reporte_disponibilidad_resumen.xml',
        'views/conciliacion_automatica.xml',
        'wizard/conciliar.xml',
        'wizard/conciliacion_automatica.xml',
        'security/ir.model.access.csv',
        'security/conciliacion_bancaria_security.xml',
        
    ],
    'demo': [],
    'installable': True,
}
# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
