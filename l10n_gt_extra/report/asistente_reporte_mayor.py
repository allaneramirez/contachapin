# -*- encoding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
import time
from datetime import datetime
import xlsxwriter
import base64
import io
import logging
from io import BytesIO

class AsistenteReporteMayor(models.TransientModel):
    _name = 'l10n_gt_extra.asistente_reporte_mayor'
    _description = 'Wizard General Ledger Fiscal'

    def _default_cuenta(self):
        if len(self.env.context.get('active_ids', [])) > 0:
            return self.env.context.get('active_ids')
        else:
            return self.env['account.account'].search([]).ids

    cuentas_id = fields.Many2many("account.account", string="Cuentas", required=True, default=_default_cuenta)
    folio_inicial = fields.Integer(string="Folio Inicial", required=True, default=1)
    agrupado_por_dia = fields.Boolean(string="Agrupado por dia")
    fecha_desde = fields.Date(string="Fecha Inicial", required=True, default=lambda self: time.strftime('%Y-%m-01'))
    fecha_hasta = fields.Date(string="Fecha Final", required=True, default=lambda self: time.strftime('%Y-%m-%d'))
    name = fields.Char('Nombre archivo', size=32)
    archivo = fields.Binary('Archivo', filters='.xls')

    def print_report(self):
        data = {
             'ids': [],
             'model': 'l10n_gt_extra.asistente_reporte_mayor',
             'form': self.read()[0]
        }
        return self.env.ref('l10n_gt_extra.action_reporte_mayor').report_action(self, data=data)

    def print_report_excel(self):
        for w in self:
            dict = {}
            dict['fecha_hasta'] = w['fecha_hasta']
            dict['fecha_desde'] = w['fecha_desde']
            dict['agrupado_por_dia'] = w['agrupado_por_dia']
            dict['cuentas_id'] =[x.id for x in w.cuentas_id]
            res = self.env['report.l10n_gt_extra.reporte_mayor'].lineas(dict)

            f = io.BytesIO()
            libro = xlsxwriter.Workbook(f)
            worksheet = libro.add_worksheet('Reporte')
            formato_fecha = libro.add_format({'align': 'center', 'num_format': 'dd/mm/yy', 'font_size': '10'})

            worksheet.set_column('A:A', 1)
            worksheet.set_column('A:A', 10)
            worksheet.set_column('B:B', 1)
            worksheet.set_column('B:B', 25)
            worksheet.set_column('C:C', 1)
            worksheet.set_column('C:C', 8)
            worksheet.set_column('D:D', 1)
            worksheet.set_column('D:D', 15)
            worksheet.set_column('E:E', 1)
            worksheet.set_column('E:E', 12)
            worksheet.set_column('F:F', 1)
            worksheet.set_column('F:F', 12)
            worksheet.set_column('G:G', 1)
            worksheet.set_column('G:G', 12)

            format1 = libro.add_format(
                {'border': 1, 'align': 'center', 'bold': True, 'font_name': 'Calibri', 'font_size': '11'})
            format2 = libro.add_format({'border': 1, 'align': 'center', 'font_name': 'Calibri', 'font_size': '10'})

            format3 = libro.add_format(
                {'border': 1, 'align': 'center', 'bold': True, 'font_name': 'Calibri', 'font_size': '10'})
            format4 = libro.add_format({'align': 'center', 'font_name': 'Calibri', 'font_size': '10'})
            format5 = libro.add_format({'align': 'right', 'font_name': 'Calibri', 'font_size': '10','num_format': '#,##0.00'})
            format6 = libro.add_format({'border': 1, 'align': 'right', 'font_name': 'Calibri', 'font_size': '10'})
            tot = libro.add_format(
                {'align': 'center', 'bold': True, 'font_name': 'Calibri', 'font_size': '10'})
            tot_blank = libro.add_format(
                {'border': 0, 'align': 'center', 'bold': True, 'font_name': 'Calibri', 'font_size': '10'})
            tot_blank2 = libro.add_format(
                {'border': 1, 'align': 'center', 'bold': True, 'font_name': 'Calibri', 'font_size': '10'})
            asiento = libro.add_format(
                {'align': 'left', 'bold': True, 'font_name': 'Calibri', 'font_size': '10'})
            tot1 = libro.add_format(
                {'border': 3, 'align': 'right', 'bold': True, 'font_name': 'Calibri', 'font_size': '10'})
            tot3 = libro.add_format(
                {'align': 'right', 'bold': True, 'font_name': 'Calibri', 'font_size': '10','num_format': '#,##0.00'})
            tot2 = libro.add_format(
                {'border': 0, 'align': 'right', 'bold': True, 'font_name': 'Calibri', 'font_size': '10','num_format': '#,##0.00'})
            merge_format = libro.add_format({'border': 1, 'align': 'center', 'font_name': 'Calibri', 'font_size': '11'})
            merge_format2 = libro.add_format(
                {'border': 1, 'align': 'center', 'font_name': 'Calibri', 'font_size': '11'})

            format1.set_border_color('#ffffff')
            format2.set_border_color('#000000')
            format3.set_border_color('#ffffff')
            format4.set_border_color('#ffffff')
            format5.set_border_color('#ffffff')
            formato_fecha.set_border_color('#ffffff')
            format6.set_border_color('#ffffff')
            tot.set_border_color('#ffffff')
            tot_blank.set_border_color('#000000')
            tot_blank.set_bottom(0)
            tot1.set_border_color('#000000')
            tot3.set_border_color('#ffffff')
            tot1.set_top(1)
            tot1.set_bottom(6)
            format2.set_bottom(1)
            tot_blank2.set_border_color('#000000')
            tot_blank2.set_bottom(1)
            tot2.set_border_color('#000000')
            tot2.set_right(0)
            tot2.set_top(1)
            tot2.set_bottom(6)
            merge_format.set_border_color('#ffffff')
            merge_format2.set_border_color('#ffffff')

            worksheet.merge_range('A1:G1', '', merge_format)
            worksheet.merge_range('A2:G2', str(w.cuentas_id[0].company_id.partner_id.name), merge_format)
            worksheet.merge_range('A3:G3', 'NIT:' + ' ' + str(w.cuentas_id[0].company_id.partner_id.vat), merge_format)
            worksheet.merge_range('A4:G4', 'LIBRO MAYOR GENERAL', format1)
            worksheet.merge_range('A5:G5', 'Del  ' + str(datetime.strftime(w['fecha_desde'],'%d de %B de %Y')) + '  al  '+str(datetime.strftime(w['fecha_hasta'],'%d de  %B de %Y')), merge_format)
            worksheet.merge_range('A6:G6', '(Cifras expresadas en Quetzales)', merge_format)
            worksheet.merge_range('A7:G7', '', merge_format)

            row = 4
            worksheet.write(row, 6, '', merge_format2)
            row += 3

            worksheet.write(row, 0, 'CODIGO', format2)
            worksheet.write(row, 1, 'NOMBRE DE CUENTA', format2)
            worksheet.write(row, 2, 'FECHA', format2)
            worksheet.write(row, 3, 'ASIENTO', format2)
            worksheet.write(row, 4, 'DEBE', format2)
            worksheet.write(row, 5, 'HABER', format2)
            # worksheet.write(row, 6, 'SALDO ACUMULADO', format2)
            if w['agrupado_por_dia']:
                worksheet.write(row, 6, 'BALANCE', format2)
            else:
                worksheet.write(row, 6, 'SALDO ACUMULADO', format2)

            row += 2
            worksheet.merge_range('A' + str(row) + ':' + 'G' + str(row), '')
            if w['agrupado_por_dia']:
                lineas = res['lineas']

                for cuenta in lineas:
                    worksheet.write(row, 0, cuenta['codigo'],tot)
                    worksheet.write(row, 1, cuenta['cuenta'],asiento)
                    # worksheet.write(row, 3, cuenta['saldo_inicial'],format2)
                    # worksheet.write(row, 4, cuenta['total_debe'])
                    # worksheet.write(row, 5, cuenta['total_haber'])
                    worksheet.merge_range('C' + str(row + 1) + ':' + 'C' + str(row + 1), '', tot)
                    worksheet.merge_range('D' + str(row+1) + ':' + 'F' + str(row+1), 'Saldo Inicial', tot)
                    worksheet.write(row, 6, cuenta['saldo_inicial'],tot3)
                    fechaies = sorted(cuenta['fechas'], key=lambda object1: object1['fecha'])
                    saldo_total = cuenta['saldo_inicial']
                    for fechas in fechaies:
                        row += 1
                        worksheet.merge_range('A' + str(row + 1) + ':' + 'B' + str(row + 1), '', tot)
                        worksheet.write(row, 2, fechas['fecha'],formato_fecha)
                        worksheet.write(row, 3, 'Varios',format4)
                        worksheet.write(row, 4, fechas['debe'],format5)
                        worksheet.write(row, 5, fechas['haber'],format5)
                        saldo_total = saldo_total + fechas['debe'] - fechas['haber']
                        # worksheet.write(row, 6, fechas['saldo_final'],format5)
                        worksheet.write(row, 6, saldo_total,format5)
                    row += 1
                    # worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', tot)
                    # worksheet.merge_range('E' + str(row) + ':' + 'G' + str(row), '', tot_blank2)
                    worksheet.merge_range('A' + str(row+1) + ':' + 'D' + str(row+1), 'Totales', tot_blank)
                    worksheet.write(row, 4, cuenta['total_debe'],tot2)
                    worksheet.write(row, 5, cuenta['total_haber'],tot2)
                    # worksheet.write(row, 6, cuenta['saldo_final'],tot2)
                    # worksheet.write(row, 6, cuenta['total_balance'],tot2)
                    worksheet.write(row, 6, saldo_total,tot2)
                    row += 2
                    worksheet.merge_range('A' + str(row) + ':' + 'G' + str(row), '', tot)
            else:
                lineas = res['lineas']
                totales = res['totales']

                for cuenta in lineas:
                    worksheet.write(row, 0, cuenta['codigo'], tot)
                    worksheet.write(row, 1, cuenta['cuenta'], asiento)
                    worksheet.merge_range('C' + str(row + 1) + ':' + 'C' + str(row + 1), '', formato_fecha)
                    worksheet.merge_range('D' + str(row + 1) + ':' + 'F' + str(row + 1), 'Saldo Inicial', tot)
                    worksheet.write(row, 6, cuenta['saldo_inicial'], tot3)
                    row += 1
                    worksheet.merge_range('A' + str(row + 1) + ':' + 'D' + str(row + 1), '', tot)
                    worksheet.write(row, 4, cuenta['debe'], format5)
                    worksheet.write(row, 5, cuenta['haber'], format5)
                    row += 1
                    # worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', tot)
                    # worksheet.merge_range('E' + str(row) + ':' + 'G' + str(row), '', tot_blank2)
                    worksheet.merge_range('A' + str(row + 1) + ':' + 'D' + str(row + 1), 'Totales', tot_blank)
                    worksheet.write(row, 4, cuenta['debe'], tot2)
                    worksheet.write(row, 5, cuenta['haber'], tot2)
                    worksheet.write(row, 6, cuenta['saldo_final'], tot2)
                    row += 2
                    worksheet.merge_range('A' + str(row) + ':' + 'G' + str(row), '', tot)
            libro.close()
            datos = base64.b64encode(f.getvalue())
            self.write({'archivo':datos, 'name':'libro_mayor.xlsx'})

        return {
            'view_type': 'form',
            'view_mode': 'form',
            'res_model': 'l10n_gt_extra.asistente_reporte_mayor',
            'res_id': self.id,
            'view_id': False,
            'type': 'ir.actions.act_window',
            'target': 'new',
        }
