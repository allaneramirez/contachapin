# -*- coding: utf-8 -*-
# © 2018-Today Aktiv Software (http://www.aktivsoftware.com).
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo import fields, models, SUPERUSER_ID
from email.utils import formataddr
from dateutil.relativedelta import relativedelta


class ResUsers(models.Model):
    _inherit = "res.users"

    def get_products(self):
        self.ensure_one()
        ICPSudo = self.env['ir.config_parameter'].sudo()
        minimum_quanity = ICPSudo.get_param(
            'low_stock_notification.minimum_quanity', default='None')
        products = []
        if minimum_quanity != 'None':
            product_ids = self.env['product.product'].sudo().search(
                [('is_set_min_qty', '=', True)])
            product_level_ids = [product for product in product_ids if product.qty_available < product.min_qty]
            config_level_product_ids = self.env['product.product'].sudo().search(
                [('is_set_min_qty', '=', False), ('qty_available', '<', float(minimum_quanity)), ('product_tmpl_id.type', '=', 'product')])
            products.extend(product_level_ids)
            products.extend([product for product in config_level_product_ids])
        return products

    def get_total_quantity_sold(self, product_id):
        orders = self.env['sale.order'].sudo().search([('state', '=', 'sale'), '|',
                                                       ('date_order', '>=', fields.Date.context_today(self).strftime(
                                                           '01/%m/%Y 00:00:00')),
                                                       ('date_order', '<', (fields.Date.context_today(self) +
                                                                            relativedelta(months=1)).strftime('01/%m/%Y 23:59:59')),
                                                       ])
        total_quantity = sum([order.mapped('order_line').filtered(
            lambda x: x.product_id == product_id).product_uom_qty for order in orders])
        return total_quantity

    def _cron_low_stock_quantity(self):
        minimum_quanity = self.env['ir.config_parameter'].sudo().get_param(
            'low_stock_notification.minimum_quanity')
        if float(minimum_quanity) > 0:
            template_id = self.env.ref(
                'low_stock_notification.product_low_stock_email_template')
            email_to = [formataddr((user.name, user.partner_id.email)) for user in self.search([])
                        if user.has_group('stock.group_stock_manager')]
            if template_id and email_to:
                template_id.email_to = ','.join(email_to)
                template_id.send_mail(SUPERUSER_ID, force_send=True)
