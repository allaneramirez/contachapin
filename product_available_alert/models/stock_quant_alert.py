from odoo import models, fields, api, _

class StockProduct(models.Model):
    _inherit = 'stock.quant'

    @api.onchange('inventory_quantity')
    def _onchange_qty_available_stock(self):
        product_id = self.product_id.id
        bisel_pt_location = ['Bisel Americas °','Bisel Concepcion °','Peri Roosevelt °','Varieta °','Bisel Vistares °','Bodega Central °']
        search_domain = [
            ('location_id.name', 'in', bisel_pt_location),
            ('product_id', '=', product_id),
            ('quantity', '>', 2)
        ]


        if (self.location_id.name in bisel_pt_location and self.inventory_quantity <= 1 and self.product_id.sale_ok and
                self.product_id.type == 'product'):

            stock_quants = self.env['stock.quant'].search(search_domain)

            concat_text = ""
            for stock in stock_quants:
                if stock.quantity > 5:
                    concat_text += f"{stock.location_id.name} - Cantidad: {stock.quantity} U ***\n"

            config_settings = self.env['res.config.settings'].create({})
            notification_users = config_settings.notification_user_ids
            notification_message = f'DISPONIBLE EN: {concat_text}' if concat_text else 'NO HAY DISPONIBILIDAD'
            for user in notification_users:
                self.env['bus.bus'].sendone((self._cr.dbname, 'res.partner', user.partner_id.id),
                                        {'type': 'simple_notification', 'title': _(
                                            f'Producto: {self.product_id.name} sin stock \n en bodega "{self.location_id.name}"'),
                                         'sticky': True,
                                         'message': f'Producto: {self.product_id.name} sin stock \n en bodega "{self.location_id.name}."\n {notification_message}'


                                        })
                mail_channel = self.env['mail.channel'].search(
                    [('name', 'ilike', f'OdooBot, {user.partner_id.name}')], limit=1)
                general_channel = self.env['mail.channel'].search(
                    [('name', '=', 'Productos sin stock')], limit=1)

                if mail_channel:
                    mail_channel.send_custom_message(
                        body=f'Producto: {self.product_id.name} sin stock \n en bodega "{self.location_id.name}"\n'
                             f' {notification_message}')

                if general_channel:
                    general_channel.send_custom_message(
                        body=f'Producto: {self.product_id.name} sin stock \n en bodega "{self.location_id.name}"\n'
                             f' {notification_message}')