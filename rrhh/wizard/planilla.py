# -*- encoding: utf-8 -*-

from odoo import models, fields, api, _
import time
import base64
import xlsxwriter
import io
import logging

class rrhh_planilla_wizard(models.TransientModel):
    _name = 'rrhh.planilla.wizard'
    _description = 'Wizard de planilla'

    nomina_id = fields.Many2one('hr.payslip.run', 'Nomina', default=lambda self: self.env['hr.payslip.run'].browse(self._context.get('active_id')), required=True)
    planilla_id = fields.Many2one('rrhh.planilla', 'Planilla', required=True)
    archivo = fields.Binary('Archivo')
    name =  fields.Char('File Name', size=32)
    agrupado  = fields.Boolean('Agrupado por cuenta analítica')

    def generar_pdf(self):
        datas = {'ids': self.env.context.get('active_ids', [])}
        res = self.read([])
        res = res and res[0] or {}
        datas['form'] = res
        return self.env.ref('rrhh.action_planilla_pdf').report_action([], data=datas)

    def print_report(self):
        data = {
             'ids': [],
             'model': 'rrhh.planilla.wizard',
             'form': self.read()[0]
        }
        return self.env.ref('rrhh.action_planilla_pdf').report_action(self, data=data)

    def buscar_partida_nominas(self,slip_ids):
        cantidad_nominas_partida = 0
        partidas = {}
        for slip in slip_ids:
            if slip.move_id:
                if slip.id not in partidas:
                    partidas[slip.move_id.id] = 0
        return partidas

    def generar(self):
        for w in self:
            f = io.BytesIO()
            libro = xlsxwriter.Workbook(f)
            formato_fecha = libro.add_format({'num_format': 'dd/mm/yy','font_size': '11','font_name': 'Arial', 'align': 'center'})

            custom_format1 = libro.add_format(
                {'border': 0, 'bold': True, 'align': 'left', 'valign': 'vcenter', 'font_name': 'Arial',
                 'font_size': '13'})

            custom_format3 = libro.add_format(
                {'border': 0, 'align': 'right', 'valign': 'vcenter', 'font_name': 'Arial',
                 'font_size': '11', 'num_format': '#,##0.00'})

            custom_format8 = libro.add_format(
                {'border': 0, 'align': 'left', 'valign': 'vcenter', 'font_name': 'Arial',
                 'font_size': '11'})

            custom_format2 = libro.add_format(
                {'border': 0, 'align': 'left', 'bold': True, 'font_name': 'Arial', 'font_size': '12'})

            custom_format4 = libro.add_format(
                {'border': 1, 'align': 'center', 'font_name': 'Arial', 'valign': 'vcenter','font_size': '11','bg_color':'#ededed', 'num_format': '#,##0.00'})

            custom_format4.set_text_wrap()

            custom_format5 = libro.add_format(
                {'border': 1, 'align': 'center', 'font_name': 'Arial', 'font_size': '11','num_format': '#,##0.00'})

            custom_format6 = libro.add_format(
                {'border': 1, 'align': 'right', 'bold': True,'font_name': 'Arial', 'font_size': '11', 'num_format': '#,##0.00'})

            custom_format7 = libro.add_format(
                {'border': 0, 'align': 'left', 'font_name': 'Arial', 'font_size': '12',})

            custom_format6.set_bottom(6)


            if w.agrupado:
                # partidas_iguales, contiene un diccionario de todas las partidas de la nomina, en el caso de que unifiquen todas las nóminas
                # en una partida o en el caso que no, asi mas adelante podemos clasificar por cuenta analítica de la partida o por la cuenta analítica de la nómina
                partidas_iguales = self.buscar_partida_nominas(w.nomina_id.slip_ids)
                cuentas_analiticas = set([])
                for l in w.nomina_id.slip_ids:
                    if l.cuenta_analitica_id:
                        cuentas_analiticas.add(l.cuenta_analitica_id.name)
                    else:
                        if len(partidas_iguales) > 1:
                            if l.move_id and len(l.move_id.line_ids) > 0 and l.move_id.line_ids[0].analytic_account_id:
                                cuentas_analiticas.add(l.move_id.line_ids[0].analytic_account_id.name)
                            else:
                                cuentas_analiticas.add('Indefinido')
                        else:
                            cuentas_analiticas.add('Indefinido')
                for i in cuentas_analiticas:
                    hoja = libro.add_worksheet(i)
                    hoja.set_column('A:A', 1)
                    hoja.set_column('A:A', 7)
                    hoja.set_column('B:B', 1)
                    hoja.set_column('B:B', 10)
                    hoja.set_column('C:C', 1)
                    hoja.set_column('C:C', 20)
                    hoja.set_column('D:D', 1)
                    hoja.set_column('D:D', 8)
                    hoja.set_column('E:E', 1)
                    hoja.set_column('E:E', 10)
                    hoja.set_column('F:F', 1)
                    hoja.set_column('F:F', 8)
                    hoja.set_column('G:G', 1)
                    hoja.set_column('G:G', 10)
                    hoja.set_column('H:H', 1)
                    hoja.set_column('H:H', 10)
                    hoja.set_column('I:I', 1)
                    hoja.set_column('I:I', 10)
                    hoja.set_column('J:J', 1)
                    hoja.set_column('J:J', 10)
                    hoja.set_column('K:K', 1)
                    hoja.set_column('K:K', 10)
                    hoja.set_column('L:L', 1)
                    hoja.set_column('L:L', 10)
                    hoja.set_column('M:M', 1)
                    hoja.set_column('M:M', 10)
                    hoja.set_column('N:N', 1)
                    hoja.set_column('N:N', 10)
                    hoja.set_column('O:O', 1)
                    hoja.set_column('O:O', 10)
                    hoja.set_column('P:P', 1)
                    hoja.set_column('P:P', 10)
                    hoja.set_column('Q:Q', 1)
                    hoja.set_column('Q:Q', 10)
                    hoja.set_column('R:R', 1)
                    hoja.set_column('R:R', 10)
                    hoja.set_column('S:S', 1)
                    hoja.set_column('S:S', 10)
                    hoja.set_column('T:T', 1)
                    hoja.set_column('T:T', 10)
                    hoja.set_column('U:U', 1)
                    hoja.set_column('U:U', 10)

                    hoja.merge_range('A1:F1', w.nomina_id.company_id.name, custom_format1)
                    hoja.write(1, 0, 'Planilla', custom_format2)
                    hoja.merge_range('B2:F2', w.nomina_id.name, custom_format7)
                    hoja.write(2, 0, 'Periodo', custom_format2)
                    hoja.write(2, 1, 'Del ', custom_format3)
                    hoja.write(2, 2, w.nomina_id.date_start, formato_fecha)
                    hoja.write(2, 3, 'Al ', custom_format3)
                    hoja.write(2, 4, w.nomina_id.date_end, formato_fecha)

                    linea = 4
                    num = 1

                    hoja.set_row(linea, 30)
                    hoja.write(linea, 0, 'No', custom_format4)
                    hoja.write(linea, 1, 'Cod. de empleado', custom_format4)
                    hoja.write(linea, 2, 'Nombre de empleado', custom_format4)
                    hoja.write(linea, 3, 'Fecha de ingreso', custom_format4)
                    hoja.write(linea, 4, 'Puesto', custom_format4)
                    hoja.write(linea, 5, 'Dias', custom_format4)

                    totales = []
                    columna = 6
                    for c in w.planilla_id.columna_id:
                        hoja.write(linea, columna, c.name, custom_format4)
                        columna += 1
                        totales.append(0)
                    totales.append(0)

                    hoja.write(linea, columna, 'Liquido a recibir', custom_format4)
                    hoja.write(linea, columna+1, 'Banco a depositar', custom_format4)
                    hoja.write(linea, columna+2, 'Cuenta a depositar', custom_format4)
                    hoja.write(linea, columna+3, 'Observaciones', custom_format4)
                    hoja.write(linea, columna+4, 'Cuenta analítica', custom_format4)
                    for l in w.nomina_id.slip_ids:
                        cuenta_analitica = False
                        if l.cuenta_analitica_id:
                            cuenta_analitica = l.cuenta_analitica_id.name
                        else:
                            if len(partidas_iguales) > 1:
                                if l.move_id and len(l.move_id.line_ids) > 0 and l.move_id.line_ids[0].analytic_account_id:
                                    cuenta_analitica = l.move_id.line_ids[0].analytic_account_id.name
                        if cuenta_analitica:
                            if cuenta_analitica == i:
                                linea += 1
                                dias = 0
                                total_salario = 0

                                hoja.write(linea, 0, num,custom_format8)
                                hoja.write(linea, 1, l.employee_id.codigo_empleado,custom_format8)
                                hoja.write(linea, 2, l.employee_id.name,custom_format8)
                                hoja.write(linea, 3, l.contract_id.date_start,formato_fecha)
                                hoja.write(linea, 4, l.employee_id.job_id.name,custom_format8)
                                work = -1
                                trabajo = -1
                                for d in l.worked_days_line_ids:
                                    if d.code == 'TRABAJO100':
                                        trabajo = d.number_of_days
                                    elif d.code == 'WORK100':
                                        work = d.number_of_days
                                if trabajo >= 0:
                                    dias += trabajo
                                else:
                                    dias += work
                                hoja.write(linea, 5, dias,custom_format8)

                                columna = 6
                                for c in w.planilla_id.columna_id:
                                    reglas = [x.id for x in c.regla_id]
                                    entradas = [x.name for x in c.entrada_id]
                                    total_columna = 0
                                    for r in l.line_ids:
                                        if r.salary_rule_id.id in reglas:
                                            total_columna += r.total
                                    for r in l.input_line_ids:
                                        if r.name in entradas:
                                            total_columna += r.amount
                                    if c.sumar:
                                        total_salario += total_columna
                                    totales[columna-6] += total_columna

                                    hoja.write(linea, columna, total_columna, custom_format3)
                                    columna += 1

                                totales[columna-6] += total_salario
                                hoja.write(linea, columna, total_salario,custom_format8)
                                hoja.write(linea, columna+1, l.employee_id.bank_account_id.bank_id.name,custom_format8)
                                hoja.write(linea, columna+2, l.employee_id.bank_account_id.acc_number,custom_format8)
                                hoja.write(linea, columna+3, l.note,custom_format8)
                                hoja.write(linea, columna+4, l.cuenta_analitica_id.name,custom_format8)

                                num += 1
                        else:
                            if cuenta_analitica == False and i == 'Indefinido':
                                linea += 1
                                dias = 0
                                total_salario = 0

                                hoja.write(linea, 0, num,custom_format8)
                                hoja.write(linea, 1, l.employee_id.codigo_empleado,custom_format8)
                                hoja.write(linea, 2, l.employee_id.name,custom_format8)
                                hoja.write(linea, 3, l.contract_id.date_start,formato_fecha)
                                hoja.write(linea, 4, l.employee_id.job_id.name,custom_format8)
                                work = -1
                                trabajo = -1
                                for d in l.worked_days_line_ids:
                                    if d.code == 'TRABAJO100':
                                        trabajo = d.number_of_days
                                    elif d.code == 'WORK100':
                                        work = d.number_of_days
                                if trabajo >= 0:
                                    dias += trabajo
                                else:
                                    dias += work
                                hoja.write(linea, 5, dias,custom_format8)

                                columna = 6
                                for c in w.planilla_id.columna_id:
                                    reglas = [x.id for x in c.regla_id]
                                    entradas = [x.name for x in c.entrada_id]
                                    total_columna = 0
                                    for r in l.line_ids:
                                        if r.salary_rule_id.id in reglas:
                                            total_columna += r.total
                                    for r in l.input_line_ids:
                                        if r.name in entradas:
                                            total_columna += r.amount
                                    if c.sumar:
                                        total_salario += total_columna
                                    totales[columna-6] += total_columna

                                    hoja.write(linea, columna, total_columna,custom_format2)
                                    columna += 1

                                totales[columna-6] += total_salario
                                hoja.write(linea, columna, total_salario,custom_format8)
                                hoja.write(linea, columna+1, l.employee_id.bank_account_id.bank_id.name,custom_format8)
                                hoja.write(linea, columna+2, l.employee_id.bank_account_id.acc_number,custom_format8)
                                hoja.write(linea, columna+3, l.note,custom_format8)
                                hoja.write(linea, columna+4, 'indefinido',custom_format8)

                                num += 1
                            if l.cuenta_analitica_id and l.cuenta_analitica_id.name == i:
                                linea += 1
                                dias = 0
                                total_salario = 0

                                hoja.write(linea, 0, num,custom_format3)
                                hoja.write(linea, 1, l.employee_id.codigo_empleado,custom_format3)
                                hoja.write(linea, 2, l.employee_id.name,custom_format3)
                                hoja.write(linea, 3, l.contract_id.date_start,formato_fecha)
                                hoja.write(linea, 4, l.employee_id.job_id.name,custom_format3)
                                work = -1
                                trabajo = -1
                                for d in l.worked_days_line_ids:
                                    if d.code == 'TRABAJO100':
                                        trabajo = d.number_of_days
                                    elif d.code == 'WORK100':
                                        work = d.number_of_days
                                if trabajo >= 0:
                                    dias += trabajo
                                else:
                                    dias += work
                                hoja.write(linea, 5, dias,custom_format3)

                                columna = 6
                                for c in w.planilla_id.columna_id:
                                    reglas = [x.id for x in c.regla_id]
                                    entradas = [x.name for x in c.entrada_id]
                                    total_columna = 0
                                    for r in l.line_ids:
                                        if r.salary_rule_id.id in reglas:
                                            total_columna += r.total
                                    for r in l.input_line_ids:
                                        if r.name in entradas:
                                            total_columna += r.amount
                                    if c.sumar:
                                        total_salario += total_columna
                                    totales[columna-6] += total_columna

                                    hoja.write(linea, columna, total_columna,custom_format3)
                                    columna += 1

                                totales[columna-6] += total_salario
                                hoja.write(linea, columna, total_salario,custom_format8)
                                hoja.write(linea, columna+1, l.employee_id.bank_account_id.bank_id.name,custom_format8)
                                hoja.write(linea, columna+2, l.employee_id.bank_account_id.acc_number,custom_format8)
                                hoja.write(linea, columna+3, l.note,custom_format8)
                                hoja.write(linea, columna+4, l.cuenta_analitica_id.name,custom_format8)

                                num += 1

                    hoja.merge_range('A' + str(linea + 1) + ':' + 'F' + str(linea + 1), 'TOTALES',
                                     custom_format2)
                    columna = 6
                    for t in totales:
                        hoja.write(linea+1, columna, totales[columna-6],custom_format6)
                        columna += 1
            else:
                hoja = libro.add_worksheet('reporte')
                hoja.set_column('A:A', 1)
                hoja.set_column('A:A', 7)
                hoja.set_column('B:B', 1)
                hoja.set_column('B:B', 10)
                hoja.set_column('C:C', 1)
                hoja.set_column('C:C', 20)
                hoja.set_column('D:D', 1)
                hoja.set_column('D:D', 8)
                hoja.set_column('E:E', 1)
                hoja.set_column('E:E', 10)
                hoja.set_column('F:F', 1)
                hoja.set_column('F:F', 8)
                hoja.set_column('G:G', 1)
                hoja.set_column('G:G', 10)
                hoja.set_column('H:H', 1)
                hoja.set_column('H:H', 10)
                hoja.set_column('I:I', 1)
                hoja.set_column('I:I', 10)
                hoja.set_column('J:J', 1)
                hoja.set_column('J:J', 10)
                hoja.set_column('K:K', 1)
                hoja.set_column('K:K', 10)
                hoja.set_column('L:L', 1)
                hoja.set_column('L:L', 10)
                hoja.set_column('M:M', 1)
                hoja.set_column('M:M', 10)
                hoja.set_column('N:N', 1)
                hoja.set_column('N:N', 10)
                hoja.set_column('O:O', 1)
                hoja.set_column('O:O', 10)
                hoja.set_column('P:P', 1)
                hoja.set_column('P:P', 10)
                hoja.set_column('Q:Q', 1)
                hoja.set_column('Q:Q', 10)
                hoja.set_column('R:R', 1)
                hoja.set_column('R:R', 10)
                hoja.set_column('S:S', 1)
                hoja.set_column('S:S', 10)
                hoja.set_column('T:T', 1)
                hoja.set_column('T:T', 10)
                hoja.set_column('U:U', 1)
                hoja.set_column('U:U', 10)

                hoja.merge_range('A1:F1', w.nomina_id.company_id.name, custom_format1)
                hoja.write(1, 0, 'Planilla', custom_format2)
                hoja.merge_range('B2:F2', w.nomina_id.name, custom_format7)
                hoja.write(2, 0, 'Periodo', custom_format2)
                hoja.write(2, 1, 'Del ', custom_format3)
                hoja.write(2, 2, w.nomina_id.date_start, formato_fecha)
                hoja.write(2, 3, 'Al ', custom_format3)
                hoja.write(2, 4, w.nomina_id.date_end, formato_fecha)

                linea = 4
                num = 1

                hoja.set_row(linea, 30)
                hoja.write(linea, 0, 'No',custom_format4)
                hoja.write(linea, 1, 'Cod. de empleado',custom_format4)
                hoja.write(linea, 2, 'Nombre de empleado',custom_format4)
                hoja.write(linea, 3, 'Fecha de ingreso',custom_format4)
                hoja.write(linea, 4, 'Puesto',custom_format4)
                hoja.write(linea, 5, 'Dias',custom_format4)

                totales = []
                columna = 6
                for c in w.planilla_id.columna_id:
                    hoja.write(linea, columna, c.name,custom_format4)
                    columna += 1
                    totales.append(0)
                totales.append(0)

                hoja.write(linea, columna, 'Liquido a recibir',custom_format4)
                hoja.write(linea, columna+1, 'Banco a depositar',custom_format4)
                hoja.write(linea, columna+2, 'Cuenta a depositar',custom_format4)
                hoja.write(linea, columna+3, 'Observaciones',custom_format4)
                hoja.write(linea, columna+4, 'Cuenta analítica',custom_format4)

                linea += 1
                for l in w.nomina_id.slip_ids:
                    dias = 0
                    total_salario = 0

                    hoja.write(linea, 0, num,custom_format8)
                    hoja.write(linea, 1, l.employee_id.codigo_empleado,custom_format8)
                    hoja.write(linea, 2, l.employee_id.name,custom_format8)
                    hoja.write(linea, 3, l.contract_id.date_start,formato_fecha)
                    hoja.write(linea, 4, l.employee_id.job_id.name,custom_format8)
                    work = -1
                    trabajo = -1
                    for d in l.worked_days_line_ids:
                        if d.code == 'TRABAJO100':
                            trabajo = d.number_of_days
                        elif d.code == 'WORK100':
                            work = d.number_of_days
                    if trabajo >= 0:
                        dias += trabajo
                    else:
                        dias += work
                    hoja.write(linea, 5, dias)

                    columna = 6
                    for c in w.planilla_id.columna_id:
                        reglas = [x.id for x in c.regla_id]
                        entradas = [x.name for x in c.entrada_id]
                        total_columna = 0
                        for r in l.line_ids:
                            if r.salary_rule_id.id in reglas:
                                total_columna += r.total
                        for r in l.input_line_ids:
                            if r.name in entradas:
                                total_columna += r.amount
                        if c.sumar:
                            total_salario += total_columna
                        totales[columna-6] += total_columna

                        hoja.write(linea, columna, total_columna, custom_format3)
                        columna += 1

                    totales[columna-6] += total_salario
                    hoja.write(linea, columna, total_salario,custom_format3)
                    hoja.write(linea, columna+1, l.employee_id.bank_account_id.bank_id.name,custom_format3)
                    hoja.write(linea, columna+2, l.employee_id.bank_account_id.acc_number,custom_format3)
                    hoja.write(linea, columna+3, l.note,custom_format3)
                    if l.cuenta_analitica_id:
                        hoja.write(linea, columna+4, l.cuenta_analitica_id.name,custom_format3)
                    else:
                        hoja.write(linea, columna+4, 'indefinido',custom_format3)
                    linea += 1
                    num += 1

                hoja.merge_range('A' + str(linea + 1) + ':' + 'F' + str(linea + 1), 'TOTALES',
                                 custom_format2)

                columna = 6
                for t in totales:
                    hoja.write(linea, columna, totales[columna-6],custom_format6)
                    columna += 1

            libro.close()
            datos = base64.b64encode(f.getvalue())
            self.write({'archivo': datos, 'name':'planilla.xls'})
            return {
                'context': self.env.context,
                'view_type': 'form',
                'view_mode': 'form',
                'res_model': 'rrhh.planilla.wizard',
                'res_id': self.id,
                'view_id': False,
                'type': 'ir.actions.act_window',
                'target': 'new',
            }
