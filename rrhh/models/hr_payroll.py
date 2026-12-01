# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.release import version_info
import logging
import datetime
import time
import dateutil.parser
from dateutil.relativedelta import relativedelta
from dateutil import relativedelta as rdelta
from odoo.fields import Date, Datetime
from datetime import datetime, timedelta

class HrPayslip(models.Model):
    _inherit = 'hr.payslip'

    etiqueta_empleado_ids = fields.Many2many('hr.employee.category',string='Etiqueta empleado', related='employee_id.category_ids')
    cuenta_analitica_id = fields.Many2one('account.analytic.account','Cuenta analítica')

    # Dias trabajdas de los ultimos 12 meses hasta la fecha
    def dias_trabajados_ultimos_meses(self,empleado_id,fecha):
        dias = {'days': 0}
        if empleado_id.contract_id.date_start:
            fecha_nomina = fecha
            fecha_contrato = empleado_id.contract_id.date_start
            diferencia_meses = relativedelta(fecha_nomina,fecha_contrato)
            logging.warn(diferencia_meses)
            empleado = self.env['hr.employee'].browse(empleado_id)
            if int(diferencia_meses.years) == 0:
                dias = empleado_id._get_work_days_data(fields.Datetime.to_datetime(empleado_id.contract_id.date_start),fields.Datetime.to_datetime(fecha), calendar=empleado_id.contract_id.resource_calendar_id)
            else:
                mes = relativedelta(months=12)
                fecha_inicio = fecha_nomina - mes
                dias = empleado_id._get_work_days_data(fields.Datetime.to_datetime(fecha_inicio),fields.Datetime.to_datetime(fecha), calendar=empleado_id.contract_id.resource_calendar_id)
        return dias['days']


    def existe_entrada(self,entrada_ids,entrada_id):
        existe_entrada = False
        for entrada in entrada_ids:
            if entrada.input_type_id.id == entrada_id.id:
                existe_entrada = True
        return existe_entrada

    def _obtener_entrada(self,contrato_id):
        entradas = False
        if contrato_id.structure_type_id and contrato_id.structure_type_id.default_struct_id:
            if contrato_id.structure_type_id.default_struct_id.input_line_type_ids:
                entradas = [entrada for entrada in contrato_id.structure_type_id.default_struct_id.input_line_type_ids]
        return entradas

    def calculo_rrhh(self,nomina):
        salario = self.salario_promedio(self.date_to,self.contract_id.employee_id,self.contract_id.company_id.salario_ids.ids)
        dias = self.dias_trabajados_ultimos_meses(self.contract_id.employee_id,self.date_to)
        for entrada in self.input_line_ids:
            if entrada.input_type_id.code == 'SalarioPromedio':
                entrada.amount = salario
            if entrada.input_type_id.code == 'DiasTrabajados12Meses':
                entrada.amount = dias
        return True

    def salario_promedio(self, fecha_hasta, empleado_id, reglas):
        salario = 0
        nomina_ids = self.env['hr.payslip'].search([['employee_id', '=', empleado_id.id]])
        nominas = []
        contador = 1
        meses_nominas = []
        while contador <= 12:
            mes = relativedelta(months=contador)
            resta_mes = fecha_hasta - mes
            for nomina in nomina_ids:
                nomina_mes = nomina.date_from
                if nomina_mes.month == resta_mes.month and nomina_mes.year == resta_mes.year:
                    if resta_mes not in meses_nominas:
                        meses_nominas.append({resta_mes.month: resta_mes.month})
                    else:
                        meses_nominas[resta_mes.month] = resta_mes.month
                    nominas.append(nomina)
                    for linea in nomina.line_ids:
                        if linea.salary_rule_id.id in reglas:
                            salario += linea.total
            contador += 1
        promedio = salario
        if len(meses_nominas) > 0:
            promedio = salario / len(meses_nominas)
        return promedio


    def horas_sumar(self,lineas):
        horas = 0
        dias = 0
        for linea in lineas:
            tipo_id = self.env['hr.work.entry.type'].search([('id','=',linea['work_entry_type_id'])])
            if tipo_id and tipo_id.is_leave and tipo_id.descontar_nomina == False:
                horas += linea['number_of_hours']
                dias += linea['number_of_days']
        return {'dias':dias, 'horas': horas}

    def _get_worked_day_lines(self):
        res = super(HrPayslip, self)._get_worked_day_lines()
        tipos_ausencias_ids = self.env['hr.leave.type'].search([])
        datos = self.horas_sumar(res)
        ausencias_restar = []

        dias_ausentados_restar = 0
        contracts = False
        if self.employee_id.contract_id:
            contracts = self.employee_id.contract_id

        for ausencia in tipos_ausencias_ids:
            if ausencia.work_entry_type_id and ausencia.work_entry_type_id.descontar_nomina:
                logging.warn(ausencia.work_entry_type_id.code)
                ausencias_restar.append(ausencia.work_entry_type_id.id)

        trabajo_id = self.env['hr.work.entry.type'].search([('code','=','TRABAJO100')])
        for r in res:
            tipo_id = self.env['hr.work.entry.type'].search([('id','=',r['work_entry_type_id'])])
            if tipo_id and tipo_id.is_leave == False:
                r['number_of_hours'] += datos['horas']
                r['number_of_days'] += datos['dias']

            if len(ausencias_restar)>0:
                if r['work_entry_type_id'] in ausencias_restar:
                    dias_ausentados_restar += r['number_of_days']

        if contracts:
            if contracts.date_start and self.date_from <= contracts.date_start <= self.date_to:
                dias_laborados = self.employee_id._get_work_days_data(Datetime.from_string(contracts.date_start), Datetime.from_string(self.date_to), calendar=contracts.resource_calendar_id)
                dia_inicio_contrato = int(contracts.date_start.strftime('%d'))
                res.append({'work_entry_type_id': trabajo_id.id, 'sequence': 10, 'number_of_days': (dias_laborados['days']+1 - dias_ausentados_restar) if (dias_laborados['days'] - dias_ausentados_restar) <= 30 else 30})
            elif contracts.date_end and self.date_from <= contracts.date_end <= self.date_to:
                dias_laborados = self.employee_id._get_work_days_data(Datetime.from_string(self.date_from), Datetime.from_string(contracts.date_end), calendar=contracts.resource_calendar_id)
                dias_trabajo = int(contracts.date_end.strftime('%d'))
                res.append({'work_entry_type_id': trabajo_id.id, 'sequence': 10, 'number_of_days': (dias_laborados['days'] + 1 - dias_ausentados_restar) if (dias_laborados['days'] + 1 - dias_ausentados_restar) <= 30 else 30})
            else:
                if contracts.schedule_pay == 'monthly':
                    res.append({'work_entry_type_id': trabajo_id.id,'sequence': 10,'number_of_days': 30 - dias_ausentados_restar})
                if contracts.schedule_pay == 'bi-monthly':
                    res.append({'work_entry_type_id': trabajo_id.id,'sequence': 10,'number_of_days': 15 - dias_ausentados_restar})
                # Cálculo de días para catorcena
                if contracts.schedule_pay == 'bi-weekly':
                    dias_laborados = self.employee_id._get_work_days_data(Datetime.from_string(self.date_from), Datetime.from_string(self.date_to), calendar=contracts.resource_calendar_id)
                    res.append({'work_entry_type_id': trabajo_id.id,'sequence': 10,'number_of_days': (dias_laborados['days']+1 - dias_ausentados_restar)})

        logging.warn(res)
        return res

    @api.onchange('employee_id','struct_id','contract_id', 'date_from', 'date_to')
    def _onchange_employee(self):
        res = super(HrPayslip, self)._onchange_employee()
        mes_nomina = self.date_from.strftime('%m')
        anio_nomina = self.date_from.strftime('%Y')
        dia_nomina = self.date_to.strftime('%d')
        entradas_nomina = []
        if self.contract_id:
            entradas = self._obtener_entrada(self.contract_id)
            if self.contract_id.analytic_account_id:
                self.cuenta_analitica_id = self.contract_id.analytic_account_id.id
            if entradas:
                for entrada in entradas:
                    existe_entrada = False
                    if self.input_line_ids:
                        existe_entrada = self.existe_entrada(self.input_line_ids,entrada)
                        logging.warn(existe_entrada)
                    if existe_entrada == False:
                        entradas_nomina.append((0, 0, {'input_type_id':entrada.id}))
            if entradas_nomina:
                self.input_line_ids = entradas_nomina
            self.calculo_rrhh(self)
        return res

    # cancel payslip in done state
    def action_payslip_cancel(self):
        if self.env.user.has_group('rrhh.group_payslip_cancel'):
            moves = self.mapped('move_id')
            moves.filtered(lambda x: x.state in ['posted', 'draft']).sudo().button_cancel()
            moves.with_context(force_delete=True).sudo().unlink()
            if self.filtered(lambda slip: slip.state == 'done'):
                self.line_ids.unlink()
            return self.write({'state': 'cancel'})
        else:
            res = super(HrPayslip, self).action_payslip_cancel()
            return res

    #Añade etiquetas analíticas al cerrar nomina
    def action_payslip_done(self):
        res = super(HrPayslip, self).action_payslip_done()
        for line in self.move_id.line_ids:
            rule = self.env['hr.salary.rule'].search([('name', '=' , line.name)])
            if rule.custom_analytic_tag_ids.ids or self.contract_id.custom_analytic_tag_ids:
                line.write({
                    'analytic_tag_ids': [(6, 0, rule.custom_analytic_tag_ids.ids)] if rule.custom_analytic_tag_ids.ids else [(6, 0, self.contract_id.custom_analytic_tag_ids.ids)]
                    })
        return res



    #Añade gestión de prestamos

    def action_payslip_done(self):
        res = super(HrPayslip, self).action_payslip_done()
        payment_id = self.env['loan.payment']
        for payslip in self:
            for each in payslip.loan_paymet_ids:
                payment_ids = payment_id.search([('id', '=', each.id)])
                for each_id in payment_ids:
                    if not each_id.payslip_id:
                        each_id.update({'state': 'paid', 'payslip_id': payslip.id})
        return res

    def refund_sheet(self):
        for payslip in self:
            copied_payslip = payslip.copy({'credit_note': True, 'name': _('Refund: ') + payslip.name})
            copied_payslip.action_payslip_done()
        loans_emis = self.env['loan.payment'].search([('employee_id', '=', self.employee_id.id),
                                                      ('due_date', '>=', self.date_from),
                                                      ('due_date', '<=', self.date_to),
                                                      ('payslip_id', '=', self.id),
                                                      ('state', '=', 'paid'),
                                                      ('loan_app_id.state', '=', 'paid')])
        for loan in loans_emis:
             loan.write({'state': 'draft', 'payslip_id': False})
        formview_ref = self.env.ref('hr_payroll.view_hr_payslip_form', False)
        treeview_ref = self.env.ref('hr_payroll.view_hr_payslip_tree', False)
        return {
            'name': ("Refund Payslip"),
            'view_mode': 'tree, form',
            'view_type': 'form',
            'res_model': 'hr.payslip',
            'type': 'ir.actions.act_window',
            'target': 'current',
            'domain': "[('id', 'in', %s)]" % copied_payslip.ids,
            'views': [(treeview_ref and treeview_ref.id or False, 'tree'), (formview_ref and formview_ref.id or False, 'form')],
            'context': {}
        }
    @api.depends('employee_id', 'date_from', 'date_to')
    def _compute_loan(self):
        for payroll in self:
            loans_emis = self.env['loan.payment'].search([('employee_id', '=', payroll.employee_id.id),
                                                          ('due_date', '>=', payroll.date_from),
                                                          ('due_date', '<=', payroll.date_to),
                                                          ('state', '=', 'draft'),
                                                          ('loan_app_id.state', '=', 'paid')])
            payroll.loan_paymet_ids = loans_emis

    loan_paymet_ids = fields.One2many('loan.payment', 'payslip_id', compute='_compute_loan',
                                      string='Loan EMI')



    # HABILITAR SI SE CUENTA CON VARIOS FORMATOS DE RECIBO

#class HrPayslipRun(models.Model):
#    _inherit = 'hr.payslip.run'

#    def generar_pagos(self):
#        pagos = self.env['account.payment'].search([('nomina_id', '!=', False)])
#        nominas_pagadas = []
#        for pago in pagos:
#            nominas_pagadas.append(pago.nomina_id.id)
#        for nomina in self.slip_ids:
#            if nomina.id not in nominas_pagadas:
#                total_nomina = 0
#                if nomina.employee_id.diario_pago_id and nomina.employee_id.address_home_id and nomina.state == 'done':
#                    res = self.env['report.rrhh.payslip'].lineas(nomina)
#                    total_nomina = res['totales'][0] + res['totales'][1]
#                    pago = {
#                        'payment_type': 'outbound',
#                        'partner_type': 'supplier',
#                        'payment_method_id': 2,
#                        'partner_id': nomina.employee_id.address_home_id.id,
#                        'amount': total_nomina,
#                        'journal_id': nomina.employee_id.diario_pago_id.id,
#                        'nomina_id': nomina.id
#                    }
#                    pago_id = self.env['account.payment'].create(pago)
#        return True
