# -*- encoding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
import time
import xlsxwriter
import base64
import io
from datetime import datetime
import logging

class AsistenteReporteDiario(models.TransientModel):
    _name = 'l10n_gt_extra.asistente_reporte_diario'
    _description = 'Wizard Journal Fiscal'

    def _default_cuenta(self):
        if len(self.env.context.get('active_ids', [])) > 0:
            return self.env.context.get('active_ids')
        else:
            return self.env['account.account'].search([]).ids

    cuentas_id = fields.Many2many("account.account", string="Diario", required=True, default=_default_cuenta)
    folio_inicial = fields.Integer(string="Folio Inicial", required=True, default=1)
    agrupado_por_dia = fields.Boolean(string="Agrupado por dia")
    fecha_desde = fields.Date(string="Fecha Inicial", required=True, default=lambda self: time.strftime('%Y-%m-01'))
    fecha_hasta = fields.Date(string="Fecha Final", required=True, default=lambda self: time.strftime('%Y-%m-%d'))
    name = fields.Char('Nombre archivo', size=32)
    archivo = fields.Binary('Archivo', filters='.xls')
    primer_de_asiento = fields.Integer('Primer No. de Asiento', default=1)

    def print_report(self):
        data = {
             'ids': [],
             'model': 'l10n_gt_extra.asistente_reporte_diario',
             'form': self.read()[0]
        }
        return self.env.ref('l10n_gt_extra.action_reporte_diario').report_action(self, data=data)

    def print_report_excel(self):
        for w in self:
            dict = {}
            dict['fecha_hasta'] = w['fecha_hasta']
            dict['fecha_desde'] = w['fecha_desde']
            dict['agrupado_por_dia'] = w['agrupado_por_dia']
            dict['cuentas_id'] =[x.id for x in w.cuentas_id]
            res = self.env['report.l10n_gt_extra.reporte_diario'].lineas(dict)

            f = io.BytesIO()
            libro = xlsxwriter.Workbook(f)
            worksheet = libro.add_worksheet('Reporte')
            formato_fecha = libro.add_format({'num_format': 'd-m-yyyy','align': 'center','bold': True,'font_name': 'Calibri','font_size': '10'})

            worksheet.set_column('A:A', 1)
            worksheet.set_column('A:A', 15)
            worksheet.set_column('B:B', 1)
            worksheet.set_column('B:B', 26)
            worksheet.set_column('C:C', 1)
            worksheet.set_column('C:C', 12)
            worksheet.set_column('D:D', 1)
            worksheet.set_column('D:D', 12)


            format1 = libro.add_format({'border': 1,'align': 'center','bold': True,'font_name': 'Calibri','font_size': '12'})
            format2 = libro.add_format({'border': 1,'align': 'center','font_name': 'Calibri','font_size': '10'})
            format3 = libro.add_format({'align': 'center','bold': True,'font_name': 'Calibri','font_size': '10'})
            format4 = libro.add_format({'align': 'center','font_name': 'Calibri','font_size': '10'})
            format5 = libro.add_format({'align': 'left','font_name': 'Calibri','font_size': '10'})
            format6 = libro.add_format({'align': 'right','font_name': 'Calibri','font_size': '10','num_format': '#,##0.00'})
            tot = libro.add_format({'border': 1,'align': 'left','bold': True,'font_name': 'Calibri','font_size': '10'})
            tot1 = libro.add_format({'border': 3,'align': 'right','bold': True,'font_name': 'Calibri','font_size': '10', 'num_format': '#,##0.00'})
            tot2 = libro.add_format({'border': 3,'align': 'right','bold': True,'font_name': 'Calibri','font_size': '10', 'num_format': '#,##0.00'})
            merge_format = libro.add_format({'align': 'center','font_name': 'Calibri','font_size': '11'})
            merge_format2 = libro.add_format({'border': 1, 'align': 'center','font_name': 'Calibri','font_size': '11'})


            format1.set_border_color('#ffffff')
            format2.set_border_color('#000000')
            format3.set_border_color('#ffffff')
            formato_fecha.set_border_color('#ffffff')
            format4.set_border_color('#ffffff')
            format5.set_border_color('#ffffff')
            format6.set_border_color('#ffffff')
            tot.set_border_color('#ffffff')
            tot.set_top(3)
            tot1.set_border_color('#000000')
            tot1.set_top(1)
            tot1.set_right(0)
            tot1.set_bottom(6)
            tot2.set_border_color('#000000')
            tot2.set_right(0)
            tot2.set_top(1)
            tot2.set_bottom(6)
            merge_format.set_border_color('#ffffff')
            merge_format2.set_border_color('#ffffff')

            worksheet.merge_range('A1:D1', '', merge_format)
            worksheet.merge_range('A2:D2', str(w.cuentas_id[0].company_id.partner_id.name), merge_format)
            worksheet.merge_range('A3:D3', 'NIT:'+ ' ' + str(w.cuentas_id[0].company_id.partner_id.vat) , merge_format)
            worksheet.merge_range('A4:D4', 'LIBRO DE DIARIO', format1)
            worksheet.merge_range('A5:C5', 'Del  ' + str(datetime.strftime(w['fecha_desde'],'%d de %B de %Y')) + '  Al  '+str(datetime.strftime(w['fecha_hasta'],'%d de %B de %Y')), merge_format)
            worksheet.merge_range('A6:D6', '(Cifras expresadas en Quetzales)', merge_format)
            worksheet.merge_range('A7:D7', '', merge_format)
            worksheet.merge_range('A9:D9', '', merge_format)
            worksheet.merge_range('B10:D10', '', merge_format)

            row = 4
            worksheet.write(row, 3, 'Folio No.', merge_format2)
            row += 3
            worksheet.write(row, 0, 'CUENTA', format2)
            worksheet.write(row, 1, 'NOMBRE DE CUENTA', format2)
            worksheet.write(row, 2, 'DEBE', format2)
            worksheet.write(row, 3, 'HABER', format2)

            row +=2
            if w['agrupado_por_dia']:
                lineas = res['lineas']

                for fechas in lineas:
                    row += 1
                    worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', merge_format)
                    worksheet.write(row, 0, 'Partida No: '+str(self.primer_de_asiento), format3)
                    worksheet.write(row, 1, 'Fecha: '+ str(datetime.strftime(fechas['fecha'],'%d-%m-%Y')),formato_fecha)
                    worksheet.merge_range('C' + str(row+1) + ':' + 'D' + str(row+1), '', merge_format)
                    for cuentas in fechas['cuentas']:
                        row += 1
                        worksheet.write(row, 0, cuentas['codigo'],format4)
                        worksheet.write(row, 1, cuentas['cuenta'],format5)
                        worksheet.write(row, 2, cuentas['debe'],format6)
                        worksheet.write(row, 3, cuentas['haber'],format6)
                    row += 1
                    worksheet.write(row, 1, 'Sumas iguales', tot)
                    worksheet.write(row, 2, fechas['total_debe'],tot1)
                    worksheet.write(row, 3, fechas['total_haber'],tot2)
                    self.primer_de_asiento += 1
                    row += 2
                    worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', merge_format)

            else:
                lineas = res['lineas']
                totales = res['totales']

                worksheet.write(row, 0, 'Asiento No: '+str(self.primer_de_asiento), format3)

                for linea in lineas:
                    row += 1

                    worksheet.write(row, 0, linea['codigo'],format4)
                    worksheet.write(row, 1, linea['cuenta'],format5)
                    worksheet.write(row, 2, linea['debe'],format6)
                    worksheet.write(row, 3, linea['haber'],format6)

                row += 1
                worksheet.write(row, 1, 'SUMAS IGUALES',tot)
                worksheet.write(row, 2, totales['debe'],tot1)
                worksheet.write(row, 3, totales['haber'],tot2)





            libro.close()
            datos = base64.b64encode(f.getvalue())
            self.write({'archivo':datos, 'name':'libro_diario.xlsx'})

        return {
            'view_type': 'form',
            'view_mode': 'form',
            'res_model': 'l10n_gt_extra.asistente_reporte_diario',
            'res_id': self.id,
            'view_id': False,
            'type': 'ir.actions.act_window',
            'target': 'new',
        }
