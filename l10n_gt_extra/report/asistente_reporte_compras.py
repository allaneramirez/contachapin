# -*- encoding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
from datetime import datetime
import time
import xlsxwriter
import base64
import io
import logging
from io import BytesIO
from urllib.request import urlopen


class AsistenteReporteCompras(models.TransientModel):
    _name = 'l10n_gt_extra.asistente_reporte_compras'
    _description = 'Wizard Libro Compras GT'

    diarios_id = fields.Many2many("account.journal", string="Diarios", required=True)
    impuesto_id = fields.Many2one("account.tax", string="Impuesto", required=True)
    folio_inicial = fields.Integer(string="Folio Inicial", required=True, default=1)
    fecha_desde = fields.Date(string="Fecha Inicial", required=True, default=lambda self: time.strftime('%Y-%m-01'))
    fecha_hasta = fields.Date(string="Fecha Final", required=True, default=lambda self: time.strftime('%Y-%m-%d'))
    name = fields.Char('Nombre archivo', size=32)
    archivo = fields.Binary('Archivo', filters='.xls')

    def print_report(self):
        data = {
             'ids': [],
             'model': 'l10n_gt_extra.asistente_reporte_compras',
             'form': self.read()[0]
        }
        return self.env.ref('l10n_gt_extra.action_reporte_compras').with_context(landscape=True).report_action(self, data=data)

    def print_report_excel(self):
        for w in self:
            dict = {}
            dict['fecha_hasta'] = w['fecha_hasta']
            dict['fecha_desde'] = w['fecha_desde']
            dict['impuesto_id'] = [w.impuesto_id.id, w.impuesto_id.name]
            dict['diarios_id'] =[x.id for x in w.diarios_id]

            res = self.env['report.l10n_gt_extra.reporte_compras'].lineas(dict)
            lineas = res['lineas']
            totales = res['totales']

            f = io.BytesIO()
            libro = xlsxwriter.Workbook(f)
            worksheet = libro.add_worksheet('Reporte')
            formato_fecha = libro.add_format({'num_format': 'dd/mm/yy', 'font_size': '10'})

            format1 = libro.add_format(
                {'border': 1, 'align': 'center', 'bold': True, 'font_name': 'Calibri', 'font_size': '13'})
            format2 = libro.add_format(
                {'border': 1, 'align': 'center', 'font_name': 'Century Gothic', 'font_size': '11'})
            format3 = libro.add_format(
                {'border': 1, 'align': 'center', 'bold': True, 'font_name': 'Century Gothic', 'font_size': '11'})
            format4 = libro.add_format(
                {'border': 1, 'bold': True, 'align': 'center', 'valign': 'vcenter', 'font_name': 'Century Gothic',
                 'font_size': '10', 'fg_color': '#f2f2f2'})

            format5 = libro.add_format(
                {'border': 1, 'bold': True, 'valign': 'vcenter', 'align': 'center', 'font_name': 'Calibri',
                 'font_size': '13'})
            format6 = libro.add_format({'align': 'right', 'font_name': 'Calibri', 'font_size': '10','num_format': '#,##0.00'})
            format66 = libro.add_format({'align': 'left', 'font_name': 'Calibri', 'font_size': '10'})
            format7 = libro.add_format({'border': 1, 'align': 'right', 'font_name': 'Calibri', 'font_size': '10'})
            format8 = libro.add_format(
                {'border': 1, 'align': 'center', 'font_name': 'Calibri', 'font_size': '10', 'fg_color': '#f2f2f2'})
            format9 = libro.add_format({'align': 'left', 'font_name': 'Calibri', 'font_size': '10'})
            format10 = libro.add_format({'align': 'right', 'font_name': 'Calibri', 'font_size': '10','num_format': '#,##0.00'})
            format11 = libro.add_format({'align': 'right', 'font_name': 'Calibri', 'font_size': '10', 'num_format': '#,##0'})

            format_resume = libro.add_format(
                {'border': 0, 'bold': True, 'align': 'center', 'font_name': 'Calibri', 'font_size': '10'})
            format_total = libro.add_format(
                {'border': 0, 'bold': True, 'align': 'center', 'font_name': 'Calibri', 'font_size': '10','num_format': '#,##0.00'})

            tot = libro.add_format(
                {'border': 1, 'align': 'left', 'align': 'center', 'bold': True, 'font_name': 'Century Gothic',
                 'font_size': '10'})
            tot1 = libro.add_format(
                {'border': 3, 'align': 'right', 'bold': True, 'font_name': 'Calibri', 'font_size': '10','num_format': '#,##0.00'})
            tot2 = libro.add_format(
                {'border': 3, 'align': 'right', 'bold': True, 'font_name': 'Calibri', 'font_size': '10','num_format': '#,##0.00'})
            merge_format_logo = libro.add_format(
                {'border': 1, 'align': 'center', 'font_name': 'Calibri', 'font_size': '13', 'fg_color': '#f2f2f2',
                 'valign': 'vcenter'})
            merge_format_folio = libro.add_format(
                {'border': 1, 'align': 'center', 'font_name': 'Calibri', 'font_size': '13', 'valign': 'vcenter'})
            merge_format = libro.add_format({'border': 1, 'align': 'center', 'font_name': 'Calibri', 'font_size': '13'})
            merge_format2 = libro.add_format(
                {'border': 1, 'align': 'center', 'font_name': 'Calibri', 'font_size': '11'})

            worksheet.set_column('C:C', 1)
            worksheet.set_column('C:C', 20)
            worksheet.set_column('D:D', 1)
            worksheet.set_column('D:D', 10)
            worksheet.set_column('E:E', 1)
            worksheet.set_column('E:E', 30)
            worksheet.set_column('F:F', 1)
            worksheet.set_column('F:F', 15)
            worksheet.set_column('G:G', 1)
            worksheet.set_column('G:G', 15)
            worksheet.set_column('H:H', 1)
            worksheet.set_column('H:H', 15)
            worksheet.set_column('I:I', 1)
            worksheet.set_column('I:I', 15)
            worksheet.set_column('J:J', 1)
            worksheet.set_column('J:J', 15)
            worksheet.set_column('K:K', 1)
            worksheet.set_column('K:K', 15)
            worksheet.set_column('L:L', 1)
            worksheet.set_column('L:L', 15)
            worksheet.set_column('M:M', 1)
            worksheet.set_column('M:M', 15)

            format1.set_border_color('#ffffff')
            format1.set_right(1)
            format1.set_left(1)
            format2.set_border_color('#ffffff')
            formato_fecha.set_border_color('#ffffff')
            format3.set_border_color('#ffffff')
            format4.set_border_color('#000000')

            format4.set_align('justify')
            format4.set_align('vjustify')

            format5.set_border_color('#000000')
            format6.set_border_color('#ffffff')
            format66.set_border_color('#ffffff')
            format7.set_border_color('#ffffff')
            format8.set_border_color('#000000')
            merge_format_folio.set_border_color('#ffffff')
            format9.set_border_color('#ffffff')
            format10.set_border_color('#ffffff')
            format_resume.set_border_color('#ffffff')
            tot.set_border_color('#000000')
            tot1.set_border_color('#000000')
            tot1.set_bottom(6)
            tot1.set_top(1)
            tot2.set_border_color('#000000')
            tot2.set_right(0)
            tot2.set_bottom(6)
            tot2.set_top(1)
            merge_format.set_border_color('#ffffff')
            merge_format2.set_border_color('#ffffff')

            uid = self.env['res.users'].sudo().browse(self.env.context.get('uid'))

            web_url = self.env['ir.config_parameter'].sudo().get_param('web.base.url')
            if web_url:
                url = web_url + "/web/image?model=res.company&id=" + str(uid.company_id.id) + "&field=logo"

#            buf_image = io.BytesIO(base64.b64decode(uid.company_id.logo))

            # Write the byte stream image to a cell. Note, the filename must be
            # specified. In this case it will be read from url string.
#            worksheet.insert_image('A1', "company.png", {'image_data': buf_image, 'x_scale': 0.2, 'y_scale': 0.3})

            worksheet.merge_range('A1:B4', '', format1)
            worksheet.merge_range('C1:L1', 'LIBRO DE COMPRAS Y SERVICIOS', format1)
            worksheet.merge_range('C2:L2', 'REGISTROS DEL   ' + str(datetime.strftime(w['fecha_desde'],'%d-%m-%Y')) + '    AL    '+str(datetime.strftime(w['fecha_hasta'],'%d-%m-%Y')), format2)
            worksheet.merge_range('C3:L3', str(w.diarios_id[0].company_id.partner_id.name), format3)
            worksheet.merge_range('C4:L4', 'NIT: ' + str(w.diarios_id[0].company_id.partner_id.vat), format2)
            worksheet.merge_range('C5:L5', str(w.diarios_id[0].company_id.partner_id.street), format2)
            worksheet.merge_range('C6:L6', '(Cifras expresadas en Quetzales)', format2)
            worksheet.merge_range('M1:M6', '', merge_format_folio)
            worksheet.merge_range('A5:B5', '', format1)
            worksheet.merge_range('A7:K7', '', format1)

            row = 7

            worksheet.merge_range('A8:E8', 'Datos del Documento', format4)
            worksheet.merge_range('F8:F9', 'Compra de Bienes', format4)
            worksheet.merge_range('G8:G9', 'Prestación de Servicios', format4)
            worksheet.merge_range('H8:H9', 'Combustibles', format4)
            worksheet.merge_range('I8:I9', 'Pequeños Contribuyentes', format4)
            worksheet.merge_range('J8:J9', 'Importaciones', format4)
            worksheet.merge_range('K8:K9', 'Exento', format4)
            worksheet.merge_range('L8:L9', 'IVA', format4)
            worksheet.merge_range('M8:M9', 'Monto Total', format4)

            row += 1

            worksheet.write(row, 0, 'Fecha ', format4)
            worksheet.write(row, 1, 'Tipo ', format4)
            worksheet.write(row, 2, 'Doc ', format4)
            worksheet.write(row, 3, 'NIT ', format4)
            worksheet.write(row, 4, 'Nombre del Proveedor', format4)

            for linea in lineas:
                row +=1
                worksheet.write(row, 0, linea['fecha'],formato_fecha)
                worksheet.write(row, 1, linea['tipo'],format66)
                worksheet.write(row, 2, linea['numero'],format66)
                worksheet.write(row, 3, linea['proveedor']['vat'],format66)
                worksheet.write(row, 4, linea['proveedor']['name'],format66)
                worksheet.write(row, 5, linea['compra'],format6)
                worksheet.write(row, 6, linea['servicio'],format6)
                worksheet.write(row, 7, linea['combustible'],format6)
                worksheet.write(row, 8, (linea['pequeño'] + linea['pequeño_exento']),format6)
                worksheet.write(row, 9, (linea['importacion'] + linea['importacion_exento']), format6)
                worksheet.write(row, 10, (linea['compra_exento']+linea['servicio_exento']+linea['combustible_exento']),format6)
                worksheet.write(row, 11, linea['iva'],format6)
                worksheet.write(row, 12, linea['total'],format6)

            row += 1
            worksheet.merge_range('A' + str(row + 1) + ':' + 'E' + str(row + 1), 'TOTAL', tot)
            worksheet.write(row, 5, (totales['compra']['neto']), tot1)
            worksheet.write(row, 6, (totales['servicio']['neto']), tot1)
            worksheet.write(row, 7, (totales['combustible']['neto']), tot1)
            worksheet.write(row, 8, (totales['pequeño']['neto'] + totales['pequeño']['exento']), tot1)
            worksheet.write(row, 9, (totales['importacion']['neto'] + totales['importacion']['exento']), tot1)
            worksheet.write(row, 10, (totales['servicio']['exento'] + totales['compra']['exento'] + totales['combustible']['exento']), tot1)
            worksheet.write(row, 11, (totales['compra']['iva'] + totales['servicio']['iva'] + totales['combustible']['iva'] + totales['importacion']['iva'] + totales['pequeño']['iva']), tot1)
            worksheet.write(row, 12, (totales['compra']['total'] + totales['servicio']['total'] + totales['combustible']['total'] + totales['importacion']['total'] + totales['pequeño']['total']), tot1)

            row += 1
            for r in range(0, 2):
                row += 1
                worksheet.merge_range('A' + str(row) + ':' + 'M' + str(row), '')

            row += 1
            worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', format_resume)
            worksheet.merge_range('E' + str(row) + ':' + 'J' + str(row), 'RESUMEN', format_resume)
            row += 1
            worksheet.merge_range('A' + str(row) + ':' + 'K' + str(row), '', format_resume)
            row += 1
            worksheet.merge_range('A' + str(row) + ':' + 'F' + str(row), '', format_resume)
            worksheet.write(row - 1, 6, 'EXENTO', format8)
            worksheet.write(row - 1, 7, 'NETO', format8)
            worksheet.write(row - 1, 8, 'IVA', format8)
            worksheet.write(row - 1, 9, 'TOTAL', format8)

            row += 1
            worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', format_resume)
            worksheet.merge_range('E' + str(row) + ':' + 'F' + str(row), '', format_resume)
            # worksheet.merge_range('F' + str(row) + ':' + 'F' + str(row), '', format_resume)
            worksheet.merge_range('G' + str(row) + ':' + 'G' + str(row), '', format_resume)
            worksheet.write(row - 1, 4, 'COMPRAS', format9)
            worksheet.write(row - 1, 6, totales['compra']['exento'], format10)
            worksheet.write(row - 1, 7, totales['compra']['neto'], format10)
            worksheet.write(row - 1, 8, totales['compra']['iva'], format10)
            worksheet.write(row - 1, 9, totales['compra']['total'], format10)

            row += 1
            worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', format_resume)
            worksheet.merge_range('E' + str(row) + ':' + 'F' + str(row), '', format_resume)
            # worksheet.merge_range('F' + str(row) + ':' + 'F' + str(row), '', format_resume)
            worksheet.merge_range('G' + str(row) + ':' + 'G' + str(row), '', format_resume)
            worksheet.write(row - 1, 4, 'SERVICIOS', format9)
            worksheet.write(row - 1, 6, totales['servicio']['exento'], format10)
            worksheet.write(row - 1, 7, totales['servicio']['neto'], format10)
            worksheet.write(row - 1, 8, totales['servicio']['iva'], format10)
            worksheet.write(row - 1, 9, totales['servicio']['total'], format10)

            row += 1
            worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', format_resume)
            worksheet.merge_range('E' + str(row) + ':' + 'F' + str(row), '', format_resume)
            # worksheet.merge_range('F' + str(row) + ':' + 'F' + str(row), '', format_resume)
            worksheet.merge_range('G' + str(row) + ':' + 'G' + str(row), '', format_resume)
            worksheet.write(row - 1, 4, 'COMBUSTIBLES', format9)
            worksheet.write(row - 1, 6, totales['combustible']['exento'], format10)
            worksheet.write(row - 1, 7, totales['combustible']['neto'], format10)
            worksheet.write(row - 1, 8, totales['combustible']['iva'], format10)
            worksheet.write(row - 1, 9, totales['combustible']['total'], format10)

            row += 1
            worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', format_resume)
            worksheet.merge_range('E' + str(row) + ':' + 'F' + str(row), '', format_resume)
            # worksheet.merge_range('F' + str(row) + ':' + 'F' + str(row), '', format_resume)
            worksheet.merge_range('G' + str(row) + ':' + 'G' + str(row), '', format_resume)
            worksheet.write(row - 1, 4, 'IMPORTACIONES', format9)
            worksheet.write(row - 1, 6, totales['importacion']['exento'], format10)
            worksheet.write(row - 1, 7, totales['importacion']['neto'], format10)
            worksheet.write(row - 1, 8, totales['importacion']['iva'], format10)
            worksheet.write(row - 1, 9, totales['importacion']['total'], format10)

            row += 1
            worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', format_resume)
            worksheet.merge_range('E' + str(row) + ':' + 'F' + str(row), '', format_resume)
            # worksheet.merge_range('F' + str(row) + ':' + 'F' + str(row), '', format_resume)
            worksheet.merge_range('G' + str(row) + ':' + 'G' + str(row), '', format_resume)
            worksheet.write(row - 1, 4, 'PEQUEÑOS CONTRIBUYENTES', format9)
            worksheet.write(row - 1, 6, totales['pequeño']['exento'], format10)
            worksheet.write(row - 1, 7, totales['pequeño']['neto'], format10)
            worksheet.write(row - 1, 8, totales['pequeño']['iva'], format10)
            worksheet.write(row - 1, 9, totales['pequeño']['total'], format10)

            row += 1
            worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', format_resume)
            worksheet.merge_range('E' + str(row) + ':' + 'F' + str(row), '', format_resume)
            # worksheet.merge_range('F' + str(row) + ':' + 'F' + str(row), '', format_resume)
            worksheet.merge_range('G' + str(row) + ':' + 'G' + str(row), '', format_resume)
            worksheet.write(row - 1, 4, 'TOTALES', format_total)
            worksheet.write(row - 1, 5, '', format9)
            worksheet.write(row - 1, 6,(totales['compra']['exento']+totales['servicio']['exento']+totales['combustible']['exento']+totales['importacion']['exento']+totales['pequeño']['exento']), tot2)
            worksheet.write(row - 1, 7,(totales['compra']['neto']+totales['servicio']['neto']+totales['combustible']['neto']+totales['importacion']['neto']), tot2)
            worksheet.write(row - 1, 8,(totales['compra']['iva']+totales['servicio']['iva']+totales['combustible']['iva']+totales['importacion']['iva']), tot2)
            worksheet.write(row - 1, 9,(totales['compra']['total']+totales['servicio']['total']+totales['combustible']['total']+totales['importacion']['total']), tot2)

            row += 1
            worksheet.merge_range('A' + str(row) + ':' + 'K' + str(row), '', format_resume)
            row += 1
            worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', format_resume)
            worksheet.merge_range('E' + str(row) + ':' + 'E' + str(row), '', format_resume)
            worksheet.merge_range('F' + str(row) + ':' + 'F' + str(row), '', format_resume)
            worksheet.merge_range('G' + str(row) + ':' + 'K' + str(row), '', format_resume)
            worksheet.write(row - 1, 4, 'Cantidad de documentos', format9)
            worksheet.write(row - 1, 5, totales['num_facturas'], format11)

            row += 1
            worksheet.merge_range('A' + str(row) + ':' + 'D' + str(row), '', format_resume)
            worksheet.merge_range('E' + str(row) + ':' + 'E' + str(row), '', format_resume)
            worksheet.merge_range('F' + str(row) + ':' + 'F' + str(row), '', format_resume)
            worksheet.merge_range('G' + str(row) + ':' + 'K' + str(row), '', format_resume)
            worksheet.write(row - 1, 4, 'Total credito fiscal', format9)
            worksheet.write(row - 1, 5, (totales['compra']['iva'] + totales['servicio']['iva'] + totales['combustible']['iva'] + totales['importacion']['iva'] + totales['pequeño']['iva']),
                            format10)


            libro.close()
            datos = base64.b64encode(f.getvalue())
            self.write({'archivo':datos, 'name':'libro_de_compras.xlsx'})

        return {
            'view_type': 'form',
            'view_mode': 'form',
            'res_model': 'l10n_gt_extra.asistente_reporte_compras',
            'res_id': self.id,
            'view_id': False,
            'type': 'ir.actions.act_window',
            'target': 'new',
        }

# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
