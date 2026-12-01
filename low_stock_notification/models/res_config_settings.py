# -*- coding: utf-8 -*-
# © 2018-Today Aktiv Software (http://www.aktivsoftware.com).
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo import api, fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    minimum_quanity = fields.Float(string='Minimum Quantity')

    def get_values(self):
        res = super(ResConfigSettings, self).get_values()
        res.update(
            minimum_quanity=float(self.env['ir.config_parameter'].sudo().get_param(
                'low_stock_notification.minimum_quanity')),
        )
        return res

    def set_values(self):
        super(ResConfigSettings, self).set_values()
        ICPSudo = self.env['ir.config_parameter'].sudo()
        ICPSudo.set_param("low_stock_notification.minimum_quanity", float(self.minimum_quanity))
