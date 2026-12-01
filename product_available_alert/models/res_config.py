from odoo import models, api, fields

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    notification_user_ids = fields.Many2many('res.users', string='Usuarios de Notificación')

    def set_values(self):
        super(ResConfigSettings, self).set_values()
        user_ids = self.notification_user_ids.ids
        #print(user_ids,"useridsss")
        self.env['ir.config_parameter'].sudo().set_param('product_available_alert.notification_user_ids', user_ids)

    @api.model
    def get_values(self):
        res = super(ResConfigSettings, self).get_values()
        user_ids_str = self.env['ir.config_parameter'].get_param("product_available_alert.notification_user_ids")
        if user_ids_str:
            user_ids = [int(id) for id in user_ids_str.strip('[]').split(',') if id.strip()]
        else:
            user_ids = [1]

        res.update({
            'notification_user_ids': [(6, 0, user_ids)],
        })
        return res
