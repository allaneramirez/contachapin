from odoo import api,fields, models

class CreateEmployee(models.Model):
    _inherit = 'res.users'

    is_employee = fields.Boolean('Is Employee', copy=False)
    position_id = fields.Many2one('hr.job', string='job Position')

    def unlink(self):
        employee = self.env['hr.employee'].search([('user_id','=',self.id)])
        if self.is_employee:
            employee.unlink()
        else:
            if employee:
                employee.active = False
        return super(CreateEmployee , self).unlink()


    @api.model_create_multi
    def create(self, vals):
        res = super(CreateEmployee, self).create(vals)
        if res.is_employee == True:
            if len(res.ids) > 0:
                for user in res.ids:
                    load_user = self.env['res.users'].sudo().browse(user)
                    vals_emp = {
                        'company_id': load_user.env.user.company_id.id or False,
                        'active': True,
                        'name': load_user.name,
                        'resource_calendar_id': 1,
                        'address_id': False,
                        'category_ids': [[6, False, []]],
                        'job_id': load_user.position_id.id,
                        'job_title':load_user.position_id.name,
                        'work_email': load_user.email,
                        'user_id': user,
                        'image_1920': load_user.image_1920
                    }
                    self.env['hr.employee'].create(vals_emp)

        return res

    def write(self, vals):
        res = super(CreateEmployee, self).write(vals)
        if self.is_employee == True:

            emp_id = self.env['hr.employee'].search(['|',('user_id', '=', self.id), ('active', '=', False)])

            if not emp_id:
                emp_id.create({
                    'name': self.name,
                    'image_1920': self.image_1920,
                    'job_id': self.position_id.id,
                    'job_title': self.position_id.name,
                    'user_id': self.id,
                    'work_email': self.email,
                })
            else:
                employee_active = True
                if 'active' in vals:
                    employee_active = vals.get('active')                
                emp_id.write({
                    'active': employee_active,
                    'name': self.name,
                    'image_1920': self.image_1920,
                    'job_id': self.position_id.id,
                    'job_title': self.position_id.name,
                    'work_email': self.email,
                    'user_id': self.id,
                })

        elif self.is_employee == False:
            emp_id = self.env['hr.employee'].search([('user_id', '=', self.id),('active', '=', True)])
            if emp_id:
                for rec in emp_id:
                    rec.resource_id.write({
                        'active': False
                    })

        return res
