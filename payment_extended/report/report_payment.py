   # -*- coding: utf-8 -*-

from odoo import api, models
import odoo.addons.l10n_gt_extra.a_letras

class ReportAbstractPayment(models.AbstractModel):
    _name = 'payment_extended.abstract.reporte_account_payment'

    nombre_reporte = ''

    def anio(self, o):
        partes = o.payment_date.split('-')
        if len(partes) > 0:
            return partes[0]
        else:
            return ''

    def mes(self, o):
        partes = o.payment_date.split('-')
        if len(partes) > 1:
            return partes[1]
        else:
            return ''

    def dia(self, o):
        partes = o.payment_date.split('-')
        if len(partes) > 2:
            return partes[2]
        else:
            return ''

    def totales(self, o):
        t = {'debito': 0, 'credito': 0}
        for l in o.move_line_ids:
            t['debito'] += l.debit
            t['credito'] += l.credit
        return t

    @api.model
    def _get_report_values(self, docids, data=None):
        self.model = 'account.payment'
        docs = self.env[self.model].browse(docids)

        docargs = {
            'doc_ids': docids,
            'doc_model': self.model,
            'docs': docs,
            'a_letras': odoo.addons.l10n_gt_extra.a_letras,
            'totales': self.totales,
            'anio': self.anio,
            'dia': self.dia,
            'mes': self.mes,
        }
        return docargs



class ReportPayment1(models.AbstractModel):
    _name = 'report.payment_extended.reporte_account_payment1'
    _inherit = 'payment_extended.abstract.reporte_account_payment'

    nombre_reporte = 'payment_extended.reporte_account_payment1'

class ReportPayment2(models.AbstractModel):
    _name = 'report.payment_extended.reporte_account_payment2'
    _inherit = 'payment_extended.abstract.reporte_account_payment'

    nombre_reporte = 'payment_extended.reporte_account_payment2'

class ReportPayment3(models.AbstractModel):
    _name = 'report.payment_extended.reporte_account_payment3'
    _inherit = 'payment_extended.abstract.reporte_account_payment'

    nombre_reporte = 'payment_extended.reporte_account_payment3'

class ReportPayment4(models.AbstractModel):
    _name = 'report.payment_extended.reporte_account_payment4'
    _inherit = 'payment_extended.abstract.reporte_account_payment'

    nombre_reporte = 'payment_extended.reporte_account_payment4'

class ReportPayment5(models.AbstractModel):
    _name = 'report.payment_extended.reporte_account_payment5'
    _inherit = 'payment_extended.abstract.reporte_account_payment'

    nombre_reporte = 'payment_extended.reporte_account_payment5'

class ReportPayment6(models.AbstractModel):
    _name = 'report.payment_extended.reporte_account_payment6'
    _inherit = 'payment_extended.abstract.reporte_account_payment'

    nombre_reporte = 'payment_extended.reporte_account_payment6'
    
class ReportPayment7(models.AbstractModel):
    _name = 'report.payment_extended.reporte_account_payment7'
    _inherit = 'payment_extended.abstract.reporte_account_payment'

    nombre_reporte = 'payment_extended.reporte_account_payment7'
    
class ReportPayment8(models.AbstractModel):
    _name = 'report.payment_extended.reporte_account_payment8'
    _inherit = 'payment_extended.abstract.reporte_account_payment'

    nombre_reporte = 'payment_extended.reporte_account_payment8'