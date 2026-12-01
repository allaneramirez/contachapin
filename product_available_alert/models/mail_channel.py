from odoo import models, api

class Channel(models.Model):
    _inherit = 'mail.channel'

    def send_custom_message(self, body, message_type='comment', subtype_xmlid='mail.mt_comment'):
        odoobot_id = self.env['ir.model.data'].xmlid_to_res_id("base.partner_root")
        self.ensure_one()
        self.sudo().message_post(
            body=body,
            author_id=odoobot_id,
            message_type=message_type,
            subtype_xmlid=subtype_xmlid
        )