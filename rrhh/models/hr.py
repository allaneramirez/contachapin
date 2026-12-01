# -*- coding: utf-8 -*-

from odoo import api, fields, models
import datetime
import logging
from datetime import date

class HrEmployeeBase(models.AbstractModel):
    _inherit = "hr.employee.base"

    codigo_empleado = fields.Char('Código del empleado')

class hr_employee(models.Model):
    _inherit = 'hr.employee'

#    promedio_salario = fields.function(_promedio_salario, string='Promedio Salario', digits_compute=dp.get_precision('Account')),
    numero_liquidacion = fields.Char('Numero o identificacion de liquidacion',groups="hr.group_hr_user")
    codigo_centro_trabajo = fields.Char('Codigo de centro de trabajo asignado',groups="hr.group_hr_user")
    codigo_ocupacion = fields.Char('Codigo ocupacion',groups="hr.group_hr_user")
    condicion_laboral = fields.Selection([('P', 'Permanente'), ('T', 'Temporal')], 'Condicion laboral',groups="hr.group_hr_user")

    job_id = fields.Many2one(track_visibility='onchange')
    department_id = fields.Many2one('hr.department', 'Department', track_visibility='onchange')
#    diario_pago_id = fields.Many2one('account.journal', 'Diario de Pago',groups="hr.group_hr_user")
    igss = fields.Char('IGSS',groups="hr.group_hr_user")
    irtra = fields.Char('IRTRA',groups="hr.group_hr_user")
    nit = fields.Char('NIT',groups="hr.group_hr_user")
#    recibo_id = fields.Many2one('rrhh.recibo', 'Formato de recibo',groups="hr.group_hr_user")
    nivel_academico = fields.Char('Nivel Academico',groups="hr.group_hr_user")
    profesion = fields.Char('Profesion',groups="hr.group_hr_user")
    etnia = fields.Char('Etnia',groups="hr.group_hr_user")
    idioma = fields.Char('Idioma',groups="hr.group_hr_user")
    pais_origen = fields.Many2one('res.country','Pais Origen',groups="hr.group_hr_user")
    trabajado_extranjero = fields.Boolean('A trabajado en el extranjero',groups="hr.group_hr_user")
    motivo_finalizacion = fields.Char('Motivo de finalizacion',groups="hr.group_hr_user")
    jornada_trabajo = fields.Char('Jornada de Trabajo',groups="hr.group_hr_user")
    permiso_trabajo = fields.Char('Permiso de Trabajo',groups="hr.group_hr_user")
    contacto_emergencia = fields.Many2one('res.partner','Contacto de Emergencia',groups="hr.group_hr_user")
    marital = fields.Selection(selection_add=[('separado', 'Separado(a)'),('unido', 'Unido(a)')],groups="hr.group_hr_user")
    edad = fields.Char(string="Edad")
    vecindad_dpi = fields.Char('Vecindad DPI',groups="hr.group_hr_user")
   # tarjeta_salud = fields.Boolean('Tarjeta de salud',groups="hr.group_hr_user")
   # tarjeta_manipulacion = fields.Boolean('Tarjeta de manipulación',groups="hr.group_hr_user")
   # tarjeta_pulmones = fields.Boolean('Tarjeta de pulmones',groups="hr.group_hr_user")
   # tarjeta_fecha_vencimiento = fields.Date('Fecha de vencimiento tarjeta de salud',groups="hr.group_hr_user")
    codigo_empleado = fields.Char('Código del empleado',groups="hr.group_hr_user")
    departamento_id = fields.Many2one('res.country.state','Departmento',groups="hr.group_hr_user")
    pais_id = fields.Many2one('res.country','Pais',groups="hr.group_hr_user")
    documento_identificacion = fields.Char('Tipo documento identificacion',groups="hr.group_hr_user")
    forma_trabajo_extranjero = fields.Char('Forma trabajada en el extranjero',groups="hr.group_hr_user")
    pais_trabajo_extranjero_id = fields.Many2one('res.country','Pais trabajado en el extranjero',groups="hr.group_hr_user")
    finalizacion_laboral_extranjero = fields.Char('Motivo de finalización de la relación laboral en el extranjero',groups="hr.group_hr_user")
    pueblo_pertenencia = fields.Char('Pueblo de pertenencia',groups="hr.group_hr_user")
    primer_nombre = fields.Char('Primer nombre',groups="hr.group_hr_user")
    segundo_nombre = fields.Char('Segundo nombre',groups="hr.group_hr_user")
    primer_apellido = fields.Char('Primer apellido',groups="hr.group_hr_user")
    segundo_apellido = fields.Char('Segundo apellido',groups="hr.group_hr_user")
    apellido_casada = fields.Char('Apellido casada',groups="hr.group_hr_user")
    centro_trabajo_id = fields.Many2one('res.company.centro_trabajo',strin='Centro de trabajo',groups="hr.group_hr_user")


    @api.onchange('birthday')
    def onchange_employee_birthday(self):
        if self.birthday:
            today = date.today()
            age = today.year - self.birthday.year - (
                    (today.month, today.day) < (self.birthday.month, self.birthday.day))
            self.edad = str(age)

    def _compute_cantidad_prestamos(self):
        contract_data = self.env['rrhh.prestamo'].sudo().read_group([('employee_id', 'in', self.ids)], ['employee_id'], ['employee_id'])
        result = dict((data['employee_id'][0], data['employee_id_count']) for data in contract_data)
        for employee in self:
            employee.cantidad_prestamos = result.get(employee.id, 0)
