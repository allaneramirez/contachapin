# -*- encoding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
import time
import xlsxwriter
import base64
import io
import logging

class AsistenteReporteBancoResumido(models.TransientModel):
    _name = 'conciliacion.bancaria.asistente.reporte.banco.resumido'
    _description = 'asistente reporte resumido'
    
    def _default_cuenta(self):
        if len(self.env.context.get('active_ids', [])) > 0:
            return self.env.context.get('active_ids')[0]
        else:
            return None

    cuenta_bancaria_id = fields.Many2one('account.account', string='Cuenta', required=True, default=_default_cuenta)
    fecha_desde = fields.Date(string='Fecha Inicial', required=True, default=lambda self: time.strftime('%Y-%m-01'))
    fecha_hasta = fields.Date(string='Fecha Final', required=True, default=lambda self: time.strftime('%Y-%m-%d'))
    saldo_banco = fields.Float('Saldo Banco')
    name = fields.Char('Nombre archivo', size=32)
    archivo = fields.Binary('Archivo', filters='.xls')

    def print_report(self):
        data = {
             'ids': [],
             'model': 'conciliacion.bancaria.asistente.reporte.banco.resumido',
             'form': self.read()[0]
        }
        return self.env.ref('conciliacion_bancaria.conciliacion_bancaria_action_reporte_banco_resumido').report_action(self, data=data)

    def balance_final(self, datos):
        self.env.cr.execute(
            'select coalesce(sum(debit) - sum(credit), 0) as balance, coalesce(sum(amount_currency), 0) as balance_moneda from account_move_line where account_id = %s and date <= %s',
            (datos.cuenta_bancaria_id.id, datos.fecha_hasta))
        return self.env.cr.dictfetchall()[0]

    def reporte(self, datos):
        print("1111111",datos)
        cuenta = self.env['account.account'].browse(datos.cuenta_bancaria_id.id)
        encabezado = {}
        encabezado['cuenta'] = cuenta
        if cuenta.currency_id:
            encabezado['moneda'] = cuenta.currency_id
        else:
            encabezado['moneda'] = cuenta.company_id.currency_id

        encabezado['fecha_desde'] = datos.fecha_desde
        encabezado['fecha_hasta'] = datos.fecha_hasta

        balance_final = self.balance_final(datos)
        if balance_final['balance_moneda']:
            balance = balance_final['balance_moneda']
        else:
            balance = balance_final['balance']

        resumen = {
            'ck_tr_pend_cambio': 0,
            'dep_transito': 0,
            'deb_registrados_mas': 0,
            'cred_registrados_mas': 0,
            'saldo_conciliado_banco': datos.saldo_banco,
            'balance_final': balance,
            'ck_tr_pend_registro': 0,
            'dep_pend_registro': 0,
            'deb_pend_registro': 0,
            'cred_pend_registro': 0,
            'saldo_conciliado_compania': balance,
        }

        lineas = {}
        lineas['cheque'] = []
        lineas['deposito'] = []
        lineas['nota_debito'] = []
        lineas['nota_credito'] = []
        move_lines = self.env['account.move.line'].search(
            [('account_id', '=', datos.cuenta_bancaria_id.id), ('conciliado_banco', '=', False), ('excluir_de_conciliacion', '=', False), ('parent_state','=','posted'),
             ('date', '<=', datos.fecha_hasta)], order='date')
        for linea in move_lines:
            detalle = {
                'fecha': linea.date,
                'documento': linea.move_id.name if linea.move_id else '',
                'nombre': linea.partner_id.name or linea.ref or '',
                #'concepto': (linea.ref if linea.ref else '') + (linea.name if linea.name else ''),
                'concepto': (linea.name if linea.name else ''),
                'debito': linea.debit,
                'credito': linea.credit,
                'moneda': linea.company_id.currency_id,

            }

            if linea.amount_currency:
                detalle['moneda'] = linea.currency_id
                if linea.amount_currency > 0:
                    detalle['debito'] = linea.amount_currency
                else:
                    detalle['credito'] = -1 * linea.amount_currency

            if linea.journal_id.tipo_movimiento == 'cheque':
                lineas['cheque'].append(detalle)
                resumen['ck_tr_pend_cambio'] += linea.debit - linea.credit
            elif linea.journal_id.tipo_movimiento == 'deposito':
                lineas['deposito'].append(detalle)
                resumen['dep_transito'] += linea.debit - linea.credit
            elif linea.journal_id.tipo_movimiento == 'nota_debito':
                lineas['nota_debito'].append(detalle)
                resumen['deb_registrados_mas'] += linea.debit - linea.credit
            elif linea.journal_id.tipo_movimiento == 'nota_credito':
                lineas['nota_credito'].append(detalle)
                resumen['cred_registrados_mas'] += linea.debit - linea.credit

        resumen['ck_tr_pend_cambio'] = abs(resumen['ck_tr_pend_cambio'])
        resumen['dep_transito'] = abs(resumen['dep_transito'])
        resumen['deb_registrados_mas'] = abs(resumen['deb_registrados_mas'])
        resumen['cred_registrados_mas'] = abs(resumen['cred_registrados_mas'])

        resumen['saldo_conciliado_banco'] = resumen['saldo_conciliado_banco'] - resumen['ck_tr_pend_cambio'] + resumen[
            'dep_transito'] - resumen['deb_registrados_mas'] + resumen['cred_registrados_mas']

        lineas['pendientes_cheque'] = []
        lineas['pendientes_deposito'] = []
        lineas['pendientes_nota_debito'] = []
        lineas['pendientes_nota_credito'] = []
        for movimiento in self.env['conciliacion_bancaria.pendiente'].search(
                [('account_id', '=', datos.cuenta_bancaria_id.id), ('fecha', '<=', datos['fecha_hasta'])],
                order='fecha'):
            detalle = {
                'fecha': movimiento.fecha,
                'tipo_documento': movimiento.tipo_documento,
                'numero_documento': movimiento.numero_documento,
                'monto': movimiento.monto,
            }
            if movimiento.tipo_movimiento == 'cheque':
                lineas['pendientes_cheque'].append(detalle)
                resumen['ck_tr_pend_registro'] += movimiento.monto
            elif movimiento.tipo_movimiento == 'deposito':
                lineas['pendientes_deposito'].append(detalle)
                resumen['dep_pend_registro'] += movimiento.monto
            elif movimiento.tipo_movimiento == 'nota_debito':
                lineas['pendientes_nota_debito'].append(detalle)
                resumen['deb_pend_registro'] += movimiento.monto
            elif movimiento.tipo_movimiento == 'nota_credito':
                lineas['pendientes_nota_credito'].append(detalle)
                resumen['cred_pend_registro'] += movimiento.monto

        resumen['ck_tr_pend_registro'] = abs(resumen['ck_tr_pend_registro'])
        resumen['dep_pend_registro'] = abs(resumen['dep_pend_registro'])
        resumen['deb_pend_registro'] = abs(resumen['deb_pend_registro'])
        resumen['cred_pend_registro'] = abs(resumen['cred_pend_registro'])

        resumen['saldo_conciliado_compania'] = resumen['balance_final'] - resumen['ck_tr_pend_registro'] + resumen[
            'dep_pend_registro'] - resumen['deb_pend_registro'] + resumen['cred_pend_registro']

        currency_name = ''
        if encabezado.get('moneda'):
            currency_name = encabezado.get('moneda').name

        return {'encabezado': encabezado, 'lineas': lineas, 'resumen': resumen, 'currency': currency_name}

    #custom excel code
    def print_report_excel(self):
        for w in self:
            reporte = self.reporte(w)
            f = io.BytesIO()
            libro = xlsxwriter.Workbook(f)
            worksheet = libro.add_worksheet('Reporte')

            formatTITLE1 = libro.add_format(
                {'border': 0, 'bold': True, 'align': 'center', 'valign': 'vcenter', 'font_name': 'Arial',
                 'font_size': '13'})
            formatSUBTITLE = libro.add_format(
                {'border': 0, 'bold': True, 'align': 'left', 'valign': 'vcenter', 'font_name': 'Arial',
                 'font_size': '12', 'underline': '1'})
            formatheadtabla = libro.add_format(
                {'border': 1, 'bold': True, 'align': 'center', 'valign': 'vcenter', 'font_name': 'Arial',
                 'font_size': '10', 'fg_color': '#dcdcdc'})
            formatdetalle = libro.add_format(
                {'border': 1, 'border_color': '#a6a6a6', 'bold': False, 'align': 'left', 'valign': 'vcenter', 'font_name': 'Arial',
                 'font_size': '10'})
            format1 = libro.add_format(
                {'border': 1, 'align': 'center', 'valign': 'vcenter', 'font_name': 'Arial',
                 'font_size': '10', 'fg_color': '#ffffff'})
            format2 = libro.add_format(
                {'border': 1, 'bold': True, 'align': 'left', 'valign': 'vcenter', 'font_name': 'Arial',
                 'font_size': '10', 'fg_color': '#ffffff'})
            format3 = libro.add_format(
                {'border': 1, 'bold': True, 'align': 'right', 'valign': 'vcenter', 'font_name': 'Arial',
                 'font_size': '10', 'fg_color': '#ffffff'})

            formatnumerohead = libro.add_format({'num_format': '#,##0.00','border': 1, 'bold': False, 'align': 'right', 'valign': 'vcenter', 'font_name': 'Arial',
                 'font_size': '10'})
            formatnumerototal = libro.add_format(
                {'num_format': '#,##0.00', 'border': 1, 'bold': True, 'align': 'right', 'valign': 'vcenter',
                 'font_name': 'Arial',
                 'font_size': '11'})
            formatnumero = libro.add_format(
                {'num_format': '#,##0.00', 'border': 1, 'border_color': '#a6a6a6', 'bold': False, 'align': 'right', 'valign': 'vcenter',
                 'font_name': 'Arial',
                 'font_size': '10'})
            formatofechahead = libro.add_format({'border': 1, 'align': 'center', 'valign': 'vcenter', 'num_format': 'dd/mm/yy', 'font_size': '10'})
            formatfechadetail = libro.add_format(
                {'border': 1, 'border_color': '#a6a6a6', 'align': 'center', 'valign': 'vcenter',
                 'num_format': 'dd/mm/yy', 'font_size': '10'})

            worksheet.set_column('A:A', 1)
            worksheet.set_column('A:A', 10)
            worksheet.set_column('B:B', 1)
            worksheet.set_column('B:B', 15)
            worksheet.set_column('C:C', 1)
            worksheet.set_column('C:C', 15)
            worksheet.set_column('D:D', 1)
            worksheet.set_column('D:D', 15)
            worksheet.set_column('E:E', 1)
            worksheet.set_column('E:E', 15)
            worksheet.set_column('E:E', 1)
            worksheet.set_column('E:E', 15)

            uid = self.env['res.users'].sudo().browse(self.env.context.get('uid'))


            worksheet.merge_range('A2:F2', reporte['encabezado']['cuenta']['company_id']['name'], formatTITLE1)
            worksheet.merge_range('A1:F1', 'REPORTE DE CONCILIACION BANCARIA', formatTITLE1)

            row = 5
            worksheet.merge_range('A5:C5', 'RESUMEN DE CONCILIACION', formatSUBTITLE)


            row = 6

            worksheet.write(row, 1, 'Cuenta bancaria:', format2)
            worksheet.write(row, 2, reporte['encabezado']['cuenta']['code'], format1)
            worksheet.write(row, 3, 'Moneda:', format2)
            worksheet.write(row, 4, reporte['encabezado']['moneda']['name'], format1)

            row = 7

            worksheet.write(row, 1, 'Desde:', format2)
            worksheet.write(row, 2, (reporte['encabezado']['fecha_desde']), formatofechahead)
            worksheet.write(row, 3, 'Hasta', format2)
            worksheet.write(row, 4, (reporte['encabezado']['fecha_hasta']), formatofechahead)

            row = 11

            worksheet.merge_range('A11:B11', 'Saldo Final Banco' + '   ', format3)
            worksheet.write(row-1, 2, (w.saldo_banco) , formatnumerohead)
            worksheet.merge_range('D11:E11', 'Saldo Final Contabilidad' + '   ', format3)
            worksheet.write(row-1, 5, (reporte['resumen']['balance_final']) , formatnumerohead)

            row += 1

            worksheet.merge_range('A' + str(row) + ':' + 'B' + str(row), '- Cheques en Circulación' + '   ', format3)
            worksheet.write(row-1, 2, (reporte['resumen']['ck_tr_pend_cambio']) , formatnumerohead)
            worksheet.merge_range('D' + str(row) + ':' + 'E' + str(row), '- Cheques Pend. Registro' + '   ', format3)
            worksheet.write(row-1, 5, (reporte['resumen']['ck_tr_pend_registro']) , formatnumerohead)

            row += 1

            worksheet.merge_range('A' + str(row) + ':' + 'B' + str(row), '+ Dep. en Tránsito' + '   ', format3)
            worksheet.write(row - 1, 2, (reporte['resumen']['dep_transito']) , formatnumerohead)
            worksheet.merge_range('D' + str(row) + ':' + 'E' + str(row), '+ Dep. Pend. Registro' + '   ', format3)
            worksheet.write(row - 1, 5, (reporte['resumen']['dep_pend_registro']) , formatnumerohead)

            row += 1

            worksheet.merge_range('A' + str(row) + ':' + 'B' + str(row), '- Tr. Emitidas en Tránsito' + '   ', format3)
            worksheet.write(row - 1, 2, (reporte['resumen']['deb_registrados_mas']) , formatnumerohead)
            worksheet.merge_range('D' + str(row) + ':' + 'E' + str(row), '- Tr. Emitidas Pend. Registro' + '   ', format3)
            worksheet.write(row - 1, 5, (reporte['resumen']['deb_pend_registro']) , formatnumerohead)

            row += 1

            worksheet.merge_range('A' + str(row) + ':' + 'B' + str(row), '+ Tr. Recibidas en Tránsito' + '   ', format3)
            worksheet.write(row - 1, 2, (reporte['resumen']['cred_registrados_mas']) , formatnumerohead)
            worksheet.merge_range('D' + str(row) + ':' + 'E' + str(row), '+ Tr. Recibidas Pend. Registro' + '   ', format3)
            worksheet.write(row - 1, 5, (reporte['resumen']['cred_pend_registro']) , formatnumerohead)

            row += 1

            worksheet.merge_range('A' + str(row) + ':' + 'B' + str(row), 'Saldo Conciliado Banco' + '   ', format3)
            worksheet.write(row - 1, 2, (reporte['resumen']['saldo_conciliado_banco']) , formatnumerototal)
            worksheet.merge_range('D' + str(row) + ':' + 'E' + str(row), 'Saldo Conciliado Contabilidad' + '   ', format3)
            worksheet.write(row - 1, 5, (reporte['resumen']['saldo_conciliado_compania']) , formatnumerototal)

            row += 3

            worksheet.merge_range('A' + str(row) + ':' + 'F' + str(row), 'DETALLE DE DOCUMENTOS NO CONCILIADOS', formatSUBTITLE)

            row += 2

            if reporte['resumen']['ck_tr_pend_cambio'] != 0:
                worksheet.merge_range('A' + str(row) + ':' + 'C' + str(row), 'Cheques en circulación',
                                      formatSUBTITLE)
                row += 2
                lineas = reporte['lineas']['cheque']
                worksheet.write(row - 1, 0, 'FECHA',formatheadtabla)
                worksheet.write(row - 1, 1, 'DOC',formatheadtabla)
                worksheet.write(row - 1, 2, 'NOMBRE',formatheadtabla)
                worksheet.write(row - 1, 3, 'CONCEPTO',formatheadtabla)
                worksheet.write(row - 1, 4, 'CREDITO',formatheadtabla)
                worksheet.write(row - 1, 5, 'DEBITO',formatheadtabla)

                for l in lineas:
                    row+=1
                    worksheet.write(row - 1, 0, (l['fecha']), formatfechadetail)
                    worksheet.write(row - 1, 1, l['documento'], formatdetalle)
                    worksheet.write(row - 1, 2, l['nombre'], formatdetalle)
                    worksheet.write(row - 1, 3, l['concepto'], formatdetalle)
                    worksheet.write(row - 1, 4, (l['debito']) , formatnumero)
                    worksheet.write(row - 1, 5, (l['credito']) , formatnumero)

                row+=1
                worksheet.write(row - 1, 4, 'TOTAL', format2)
                worksheet.write(row - 1, 5, (reporte['resumen']['ck_tr_pend_cambio']) , formatnumerototal)

                row += 3

            if reporte['resumen']['dep_transito'] != 0:
                worksheet.merge_range('A' + str(row) + ':' + 'C' + str(row), 'Depósitos en Circulación',
                                      formatSUBTITLE)
                row += 2
                lineas = reporte['lineas']['deposito']
                worksheet.write(row - 1, 0, 'FECHA', formatheadtabla)
                worksheet.write(row - 1, 1, 'DOC', formatheadtabla)
                worksheet.write(row - 1, 2, 'NOMBRE', formatheadtabla)
                worksheet.write(row - 1, 3, 'CONCEPTO', formatheadtabla)
                worksheet.write(row - 1, 4, 'CREDITO', formatheadtabla)
                worksheet.write(row - 1, 5, 'DEBITO', formatheadtabla)

                for l in lineas:
                    row+=1
                    worksheet.write(row - 1, 0, (l['fecha']), formatfechadetail)
                    worksheet.write(row - 1, 1, l['documento'], formatdetalle)
                    worksheet.write(row - 1, 2, l['nombre'], formatdetalle)
                    worksheet.write(row - 1, 3, l['concepto'], formatdetalle)
                    worksheet.write(row - 1, 4, (l['debito']) , formatnumero)
                    worksheet.write(row - 1, 5, (l['credito']) , formatnumero)

                row += 1
                worksheet.write(row - 1, 4, 'TOTAL', format2)
                worksheet.write(row - 1, 5, (reporte['resumen']['dep_transito']) , formatnumerototal)

                row += 3

            if reporte['resumen']['deb_registrados_mas'] != 0:
                worksheet.merge_range('A' + str(row) + ':' + 'C' + str(row), 'Notas de Débito en Circulación',
                                      formatSUBTITLE)
                row += 2
                lineas = reporte['lineas']['nota_debito']
                worksheet.write(row - 1, 0, 'FECHA', formatheadtabla)
                worksheet.write(row - 1, 1, 'DOC', formatheadtabla)
                worksheet.write(row - 1, 2, 'NOMBRE', formatheadtabla)
                worksheet.write(row - 1, 3, 'CONCEPTO', formatheadtabla)
                worksheet.write(row - 1, 4, 'CREDITO', formatheadtabla)
                worksheet.write(row - 1, 5, 'DEBITO', formatheadtabla)

                for l in lineas:
                    row += 1
                    worksheet.write(row - 1, 0, (l['fecha']), formatfechadetail)
                    worksheet.write(row - 1, 1, l['documento'], formatdetalle)
                    worksheet.write(row - 1, 2, l['nombre'], formatdetalle)
                    worksheet.write(row - 1, 3, l['concepto'], formatdetalle)
                    worksheet.write(row - 1, 4, (l['debito']) , formatnumero)
                    worksheet.write(row - 1, 5, (l['credito']) , formatnumero)

                row += 1
                worksheet.write(row - 1, 4, 'TOTAL', format2)
                worksheet.write(row - 1, 5, (reporte['resumen']['deb_registrados_mas']) , formatnumerototal)
                worksheet.write(row - 1, 5, (reporte['resumen']['deb_registrados_mas']) , formatnumerototal)

                row += 3

            if reporte['resumen']['cred_registrados_mas'] != 0:
                worksheet.merge_range('A' + str(row) + ':' + 'C' + str(row), 'Notas de Crédito en Circulación',
                                      formatSUBTITLE)
                row += 2
                lineas = reporte['lineas']['nota_credito']
                worksheet.write(row - 1, 0, 'FECHA', formatheadtabla)
                worksheet.write(row - 1, 1, 'DOC', formatheadtabla)
                worksheet.write(row - 1, 2, 'NOMBRE', formatheadtabla)
                worksheet.write(row - 1, 3, 'CONCEPTO', formatheadtabla)
                worksheet.write(row - 1, 4, 'CREDITO', formatheadtabla)
                worksheet.write(row - 1, 5, 'DEBITO', formatheadtabla)

                for l in lineas:
                    row += 1
                    worksheet.write(row - 1, 0, (l['fecha']), formatfechadetail)
                    worksheet.write(row - 1, 1, l['documento'], formatdetalle)
                    worksheet.write(row - 1, 2, l['nombre'], formatdetalle)
                    worksheet.write(row - 1, 3, l['concepto'], formatdetalle)
                    worksheet.write(row - 1, 4, (l['debito']) , formatnumero)
                    worksheet.write(row - 1, 5, (l['credito']) , formatnumero)

                row += 1
                worksheet.write(row - 1, 4, 'TOTAL', format2)
                worksheet.write(row - 1, 5, (reporte['resumen']['cred_registrados_mas']) , formatnumerototal)

                row += 3

            if reporte['resumen']['ck_tr_pend_registro'] != 0:
                worksheet.merge_range('A' + str(row) + ':' + 'C' + str(row), 'Cheques Pendientes de Registro',
                                      formatSUBTITLE)
                row += 2
                lineas = reporte['lineas']['pendientes_cheque']
                worksheet.write(row - 1, 0, 'FECHA', formatheadtabla)
                worksheet.write(row - 1, 1, 'TIPO DOCUMENTO', formatheadtabla)
                worksheet.write(row - 1, 2, 'NUMERO', formatheadtabla)
                worksheet.write(row - 1, 3, 'MONTO', formatheadtabla)

                for l in lineas:
                    row += 1
                    worksheet.write(row - 1, 0, (l['fecha']), formatfechadetail)
                    worksheet.write(row - 1, 1, l['tipo_documento'], formatdetalle)
                    worksheet.write(row - 1, 2, l['numero_documento'], formatdetalle)
                    worksheet.write(row - 1, 3, (l['monto']) , formatnumero)

                row += 1
                worksheet.write(row - 1, 4, 'TOTAL', format2)
                worksheet.write(row - 1, 5, (reporte['resumen']['ck_tr_pend_registro']) ,
                                formatnumerototal)

                row += 3

            if reporte['resumen']['dep_pend_registro'] != 0:
                worksheet.merge_range('A' + str(row) + ':' + 'C' + str(row), 'Depósitos Pendientes de Registro',
                                      formatSUBTITLE)
                row += 2
                lineas = reporte['lineas']['pendientes_deposito']
                worksheet.write(row - 1, 0, 'FECHA', formatheadtabla)
                worksheet.write(row - 1, 1, 'TIPO DOCUMENTO', formatheadtabla)
                worksheet.write(row - 1, 2, 'NUMERO', formatheadtabla)
                worksheet.write(row - 1, 3, 'MONTO', formatheadtabla)

                for l in lineas:
                    row += 1
                    worksheet.write(row - 1, 0, (l['fecha']), formatfechadetail)
                    worksheet.write(row - 1, 1, l['tipo_documento'], formatdetalle)
                    worksheet.write(row - 1, 2, l['numero_documento'], formatdetalle)
                    worksheet.write(row - 1, 3, (l['monto']) , formatnumero)

                row += 1
                worksheet.write(row - 1, 4, 'TOTAL', format2)
                worksheet.write(row - 1, 5, (reporte['resumen']['dep_pend_registro']) ,
                                formatnumerototal)

                row += 3

            if reporte['resumen']['deb_pend_registro'] != 0:
                worksheet.merge_range('A' + str(row) + ':' + 'C' + str(row), 'Notas de Débito pendientes de Registro',
                                      formatSUBTITLE)
                row += 2
                lineas = reporte['lineas']['pendientes_nota_debito']
                worksheet.write(row - 1, 0, 'FECHA', formatheadtabla)
                worksheet.write(row - 1, 1, 'TIPO DOCUMENTO', formatheadtabla)
                worksheet.write(row - 1, 2, 'NUMERO', formatheadtabla)
                worksheet.write(row - 1, 3, 'MONTO', formatheadtabla)

                for l in lineas:
                    row += 1
                    worksheet.write(row - 1, 0, (l['fecha']), formatfechadetail)
                    worksheet.write(row - 1, 1, l['tipo_documento'], formatdetalle)
                    worksheet.write(row - 1, 2, l['numero_documento'], formatdetalle)
                    worksheet.write(row - 1, 3, (l['monto']) , formatnumero)

                row += 1
                worksheet.write(row - 1, 4, 'TOTAL', format2)
                worksheet.write(row - 1, 5, (reporte['resumen']['deb_pend_registro']) ,
                                formatnumerototal)

                row += 3

            if reporte['resumen']['cred_pend_registro'] != 0:
                worksheet.merge_range('A' + str(row) + ':' + 'C' + str(row), 'Notas de Crédito Pendientes de Registro',
                                      formatSUBTITLE)
                row += 2
                lineas = reporte['lineas']['pendientes_nota_credito']
                worksheet.write(row - 1, 0, 'FECHA', formatheadtabla)
                worksheet.write(row - 1, 1, 'TIPO DOCUMENTO', formatheadtabla)
                worksheet.write(row - 1, 2, 'NUMERO', formatheadtabla)
                worksheet.write(row - 1, 3, 'MONTO', formatheadtabla)

                for l in lineas:
                    row += 1
                    worksheet.write(row - 1, 0, (l['fecha']), formatfechadetail)
                    worksheet.write(row - 1, 1, l['tipo_documento'], formatdetalle)
                    worksheet.write(row - 1, 2, l['numero_documento'], formatdetalle)
                    worksheet.write(row - 1, 3, (l['monto']) , formatnumero)

                row += 1
                worksheet.write(row - 1, 4, 'TOTAL', format2)
                worksheet.write(row - 1, 5, (reporte['resumen']['cred_pend_registro']) ,
                                formatnumerototal)

            libro.close()
            datos = base64.b64encode(f.getvalue())
            self.write({'archivo': datos, 'name': "asistente_reporte_banco_resumido.xlsx"})

        return {
            'view_type': 'form',
            'view_mode': 'form',
            'res_model': 'conciliacion.bancaria.asistente.reporte.banco.resumido',
            'res_id': self.id,
            'view_id': False,
            'type': 'ir.actions.act_window',
            'target': 'new',
        }

# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
