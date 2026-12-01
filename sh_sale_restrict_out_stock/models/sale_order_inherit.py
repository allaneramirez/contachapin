# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.

from odoo import models, fields, api, _
from odoo.exceptions import UserError
from odoo.tools import float_compare


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    product_available_qty = fields.Float(
        related='product_id.qty_available', string='Available Qty')
    product_forcasted_qty = fields.Float(
        related='product_id.virtual_available', string='Forcasted Qty')


    def _check_routing(self):
        """ Verify the route of the product based on the warehouse
            return True if the product availibility in stock does not need to be verified,
            which is the case in MTO, Cross-Dock or Drop-Shipping
        """
        is_available = False
        product_routes = self.route_id or (self.product_id.route_ids + self.product_id.categ_id.total_route_ids)

        # Check MTO
        wh_mto_route = self.order_id.warehouse_id.mto_pull_id.route_id
        if wh_mto_route and wh_mto_route <= product_routes:
            is_available = True
        else:
            mto_route = False
            try:
                mto_route = self.env['stock.warehouse']._find_global_route('stock.route_warehouse0_mto', _('Make To Order'))
            except UserError:
                # if route MTO not found in ir_model_data, we treat the product as in MTS
                pass
            if mto_route and mto_route in product_routes:
                is_available = True

        # Check Drop-Shipping
        if not is_available:
            for pull_rule in product_routes.mapped('rule_ids'):
                if pull_rule.picking_type_id.sudo().default_location_src_id.usage == 'supplier' and\
                        pull_rule.picking_type_id.sudo().default_location_dest_id.usage == 'customer':
                    is_available = True
                    break

        return is_available
    
    
    @api.onchange('product_uom_qty', 'product_uom', 'route_id')
    def _onchange_product_id_check_availability(self):
        if not self.env.company.sh_sale_restrict_out_stock_is_low_stock_warning_sale:
            return {}
        
        if not self.product_id or not self.product_uom_qty or not self.product_uom:
            self.product_packaging = False
            return {}
        if self.product_id.type == 'product':
            precision = self.env['decimal.precision'].precision_get('Product Unit of Measure')
            product = self.product_id.with_context(
                warehouse=self.order_id.warehouse_id.id,
                lang=self.order_id.partner_id.lang or self.env.user.lang or 'es_ES'
            )
            product_qty = self.product_uom._compute_quantity(self.product_uom_qty, self.product_id.uom_id)
            if float_compare(product.virtual_available, product_qty, precision_digits=precision) == -1:
                is_available = self._check_routing()
                if not is_available:
                    message =  _('Usted planea vender %s %s de %s pero solo tiene %s %s disponible en %s warehouse.') % \
                            (self.product_uom_qty, self.product_uom.name, self.product_id.name, product.virtual_available, product.uom_id.name, self.order_id.warehouse_id.name)
                    # We check if some products are available in other warehouses.
                    if float_compare(product.virtual_available, self.product_id.virtual_available, precision_digits=precision) == -1:
                        message += _('\nHay %s %s disponibles en todos los almancenes\n\n') % \
                                (self.product_id.virtual_available, product.uom_id.name)
                        for warehouse in self.env['stock.warehouse'].search([]):
                            quantity = self.product_id.with_context(warehouse=warehouse.id).virtual_available
                            if quantity > 0:
                                message += "%s: %s %s\n" % (warehouse.name, quantity, self.product_id.uom_id.name)
                    warning_mess = {
                        'title': _('¡No hay suficiente inventario!'),
                        'message' : message
                    }
                    return {'warning': warning_mess}
        return {}
    

class SaleOrder(models.Model):
    _inherit = "sale.order"

    def action_confirm(self):
        res = super(SaleOrder, self).action_confirm()
        message = ""
        if self:
            for rec in self:
                if rec.order_line and rec.company_id.product_out_of_stock and rec.company_id.stock_check == 'basis_of_on_hand_qty':
                    for line in rec.order_line:
                        if line.product_id.type == 'product' and line.product_uom_qty > line.product_available_qty:
                            message += "Usted no puede confirmar este pedido debido a las siguientes razones:\n\nHa agregado %s %s de %s pero solo tiene %s %s disponible en tu yourCompany Almacen.\n" % (
                                line.product_uom_qty, line.product_uom.name, line.product_id.name, line.product_available_qty, line.product_uom.name)

                elif rec.order_line and rec.company_id.product_out_of_stock and rec.company_id.stock_check == 'basis_of_forcasted_qty':
                    for line in rec.order_line:
                        if line.product_id.type == 'product' and line.product_uom_qty > line.product_forcasted_qty:
                            message += "Usted no puede confirmar este pedido debido a las siguientes razones:\n\nHa agregado %s %s de %s pero solo tiene %s %s disponible en yourCompany Almacen.\n" % (
                                line.product_uom_qty, line.product_uom.name, line.product_id.name, line.product_forcasted_qty, line.product_uom.name)

        if message:
            raise UserError(message)
        else:
            return res
