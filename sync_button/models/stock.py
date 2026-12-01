from odoo import api, fields, models
import xmlrpc.client


class StockWarehouse(models.Model):
    _inherit = 'stock.warehouse'

    odoo_8_id = fields.Integer('Odoo 8 ID')

    def action_v8_stock_warehouse_button(self):
        url = "http://localhost:8069"
        db = "sync_8c"
        username = "admin"
        password = "admin"
        port = "8069"

        conn = xmlrpc.client.ServerProxy('{0}/xmlrpc/common?db={1}'.format(url, db, port))
        user_id = conn.login(db, username, password)
        models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(url))
        access = models.execute_kw(db, user_id, password, 'stock.warehouse', 'check_access_rights', ['read'],
                                   {'raise_exception': False})
        # stocks_vals = {
        #     'name': self.name,
        #     'code': self.code,
        # }
        # stock_browse = self.env['stock.warehouse'].browse(self.id)
        # stock_read_id = models.execute_kw(db, user_id, password, 'stock.warehouse', 'search',
        #                                   [[['name', '=', stock_browse.name], ['code', '=', self.code]]])
        # if not stock_read_id:
        #     create_stock = models.execute_kw(db, user_id, password, 'stock.warehouse', 'create', [stocks_vals])

        stock = self.env['stock.warehouse'].browse(self.id)
        for stock in self:
            stocks_vals = {
                'name': stock.name,
                'code': stock.code,
                'odoo_14_id': stock.id,
            }
            get_8_stock_id = models.execute_kw(db, user_id, password, 'stock.warehouse', 'search',
                                               [['|', ['odoo_14_id', '=', stock.id], ['code', '=', stock.code]]])
            print("get_8_stock_id===============", get_8_stock_id)
            if not get_8_stock_id:
                # create warehouse
                models.execute_kw(db, user_id, password, 'stock.warehouse', 'create', [stocks_vals])
            else:
                # update warehouse
                models.execute_kw(db, user_id, password, 'stock.warehouse', 'write', [get_8_stock_id, stocks_vals])
        return


class StockLocation(models.Model):
    _inherit = 'stock.location'

    odoo_8_id = fields.Integer('Odoo 8 ID')

    def action_v8_stock_location_button(self):
        url = "http://localhost:8069"
        db = "sync_8c"
        username = "admin"
        password = "admin"
        port = "8069"

        conn = xmlrpc.client.ServerProxy('{0}/xmlrpc/common?db={1}'.format(url, db, port))
        user_id = conn.login(db, username, password)
        models = xmlrpc.client.ServerProxy('{}/xmlrpc/2/object'.format(url))
        access = models.execute_kw(db, user_id, password, 'stock.location', 'check_access_rights', ['read'],
                                   {'raise_exception': False})

        for loc in self:
            usage = loc.usage.encode('utf8')
            location_search_ids = models.execute_kw(db, user_id, password, 'stock.location', 'search',
                                                    [[['name', '=', loc.name], ['usage', '=', usage]]])
            for location_search_id in location_search_ids:
                if location_search_id:
                    write_location = models.execute_kw(db, user_id, password, 'stock.location', 'write',
                                                       [[location_search_id], {'odoo_14_id': loc.id}])
                    loc.write({'odoo_8_id': location_search_id})
                else:
                    stocks_location_vals = {
                        'name': loc.name,
                        'scrap_location': loc.scrap_location,
                        'odoo_14_id': loc.id,
                        'usage': usage
                    }
                    create_location_stock = models.execute_kw(db, user_id, password, 'stock.location', 'create',
                                                              [stocks_location_vals])
                    loc.write({'odoo_8_id': create_location_stock})
                    # assinging parent location_id
                    stock_location_search_id = models.execute_kw(db, user_id, password, 'stock.location', 'search',
                                                                 [[['id', '=',
                                                                    loc.location_id.odoo_8_id]]])
                    if stock_location_search_id:
                        write_location = models.execute_kw(db, user_id, password, 'stock.location', 'write',
                                                           [[create_location_stock],
                                                            {'location_id': stock_location_search_id[0]}])

        return


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    odoo_8_id = fields.Integer('Odoo 8 ID')


class stockchangeproductqty(models.TransientModel):
    _inherit = 'stock.change.product.qty'

    odoo_8_id = fields.Integer('Odoo 8 ID')
    odoo_8_location_id = fields.Many2one('stock.location')

    def change_product_qty(self):
        """ Changes the Product Quantity by creating/editing corresponding quant.
        """
        warehouse = self.env['stock.warehouse'].search(
            [('company_id', '=', self.env.company.id)], limit=1
        )
        # Before creating a new quant, the quand `create` method will check if
        # it exists already. If it does, it'll edit its `inventory_quantity`
        # instead of create a new one.
        warehouse = False
        if self.odoo_8_location_id:
            warehouse = self.odoo_8_location_id.id
        else:
            warehouse = warehouse.lot_stock_id.id
        print("11111111", self.product_id)
        self.env['stock.quant'].with_context(inventory_mode=True).sudo().create({
            'product_id': self.product_id.id,
            'location_id': warehouse,
            'inventory_quantity': self.new_quantity,
        })
        return {'type': 'ir.actions.act_window_close'}
