from odoo import models, fields, api, _, exceptions


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    def button_validate(self):
        result = super(StockPicking, self).button_validate()
        bisel_pt_location = ['Bisel Americas °', 'Bisel Concepcion °', 'Peri Roosevelt °', 'Varieta °',
                             'Bisel Vistares °', 'Bodega Central °']
        # Add your additional logic here
        if result:
            if self.location_id.name in bisel_pt_location:
                for line in self.move_line_nosuggest_ids:
                    if line.product_id.type == 'product' and line.product_id.sale_ok:
                        current_stock_quants = self.env['stock.quant'].search([
                            ('location_id.name', 'in', bisel_pt_location),
                            ('location_id.name', '=', self.location_id.name),
                            ('product_id', '=', line.product_id.id),
                        ], limit=1)

                        if current_stock_quants.quantity <= 1:

                            search_domain = [
                                ('location_id.name', 'in', bisel_pt_location),
                                ('product_id', '=', line.product_id.id),
                                ('quantity', '>', 2)
                            ]

                            stock_quants = self.env['stock.quant'].search(search_domain)
                            concat_text = ""
                            for stock in stock_quants:
                                if stock.quantity > 5:
                                    concat_text += f"Bodega: {stock.location_id.name} - Cantidad: {stock.quantity} U ***\n"
                            notification_message = f'DISPONIBLE EN: {concat_text}' if concat_text else 'NO HAY DISPONIBILIDAD'
                            config_settings = self.env['res.config.settings'].create({})
                            notification_users = config_settings.notification_user_ids

                            general_channel = self.env['mail.channel'].search(
                                    [('name', '=', 'Productos sin stock')], limit=1)
                            for user in notification_users:
                                
                                self.env['bus.bus'].sendone((self._cr.dbname, 'res.partner', user.partner_id.id),
                                                            {'type': 'simple_notification', 'title': _(
                                                                f'Producto: {line.product_id.name} sin stock \n en bodega "{self.location_id.name}"'),
                                                             'message': _(f'Producto: {line.product_id.default_code} sin stock \n en bodega "{self.location_id.name}"\n'+
                                                                          f"""{notification_message}"""),
                                                             'sticky': True}
                                                            )
                                
                            if general_channel:
                                general_channel.send_custom_message(
                                    body=f'Producto: {line.product_id.default_code} sin stock \n en bodega "{self.location_id.name}"\n'
                                         f' {notification_message}')


        return result
