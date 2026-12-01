# -*- coding: utf-8 -*-
# Copyright (C) Softhealer Technologies.

from odoo import models, fields


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def _check_stock_installed(self):
        stock_app = self.env['ir.module.module'].sudo().search(
            [('name', '=', 'stock')], limit=1)
        if stock_app.state != 'installed':
            return False
        else:
            return True


    def sh_cancel(self):

        if self.company_id.cancel_delivery and self._check_stock_installed():
            if self.company_id.operation_type == 'cancel':
                if self.sudo().mapped('picking_ids'):
                    for picking in self.picking_ids:
                        if picking.picking_type_id.code == 'incoming':
                            break
                    for picking in self.picking_ids:
                        if picking.state == 'cancel':
                            continue
                        elif picking.state in ('draft', 'waiting', 'confirmed',
                                               'partially_available', 'assigned'):
                            picking.action_cancel()
                        elif picking.state == 'done':
                            ret_picktype = picking.picking_type_id.return_picking_type_id
                            wh_id = ret_picktype.warehouse_id.id
                            if ret_picktype and ret_picktype.code == 'incoming':
                                pickings_type_ret = self.env['stock.picking.type'].search([
                                    ('code', '=', 'incoming'),
                                    ('warehouse_id', '=', wh_id)])
                            elif not ret_picktype.exists():
                                pickings_type_ret = picking.picking_type_id
                            data = {'picking_type_id': pickings_type_ret[0].id}
                            reverse_picking = picking.copy(data)

                            if not self.env.context:
                                context = {}
                            else:
                                context = self.env.context.copy()
                            context.update({
                                'active_model': 'stock.picking',
                                'active_ids': [reverse_picking[0].id],
                                'active_id': (len(reverse_picking) and
                                              reverse_picking[0].id or False)})
                            reverse_picking_id = (
                                    len(reverse_picking) and reverse_picking[0].id or False)
                            print("reverse_picking_id-----------", reverse_picking_id)
                            transfer_detail = self.env['stock.immediate.transfer'].with_context(context).create(
                                {'pick_ids': [(4, reverse_picking_id)]})
                            print("transfer_detail>>>>>>>>>>>>>>>>", transfer_detail)
                            transfer_detail.process()

                            # Related delivery notes
                            picking.write({'reverse_picking_id': reverse_picking.id})

                            #
                            reverse_picking.write({'origin': picking.name})
                            reverse_picking.write({'location_id': picking.location_dest_id})
                            reverse_picking.write({'location_dest_id': picking.location_id})
                            reverse_picking.action_assign()

                            #Validate and process reverse picking
                            reverse_picking.button_validate()
                            wiz = self.env['stock.immediate.transfer'].create({
                                'pick_ids': [(4, reverse_picking.id)],
                                'immediate_transfer_line_ids': [(0, 0, {
                                    'picking_id': reverse_picking.id,
                                    'to_immediate': True,
                                })]
                            })
                            wiz.with_context(button_validate_picking_ids=reverse_picking.ids).process()


        if self.company_id.cancel_invoice:

            if self.mapped('invoice_ids'):
                if self.mapped('invoice_ids'):
                    move = self.mapped('invoice_ids')
                    move_line_ids = move.sudo().mapped('line_ids')

                    reconcile_ids = []
                    if move_line_ids:
                        reconcile_ids = move_line_ids.sudo().mapped('id')

                    reconcile_lines = self.env[
                        'account.partial.reconcile'].sudo().search([
                        '|', ('credit_move_id', 'in', reconcile_ids),
                        ('debit_move_id', 'in', reconcile_ids)
                    ])
                    payments = False
                    if reconcile_lines:
                        payments = self.env['account.payment'].search([
                            '|',
                            ('invoice_line_ids.id', 'in',
                             reconcile_lines.mapped('credit_move_id').ids),
                            ('invoice_line_ids.id', 'in',
                             reconcile_lines.mapped('debit_move_id').ids)
                        ])
                        reconcile_lines.sudo().unlink()

                        if payments:
                            payment_ids = payments
                            if payment_ids.sudo().mapped('move_id').mapped(
                                    'line_ids'):
                                payment_lines = payment_ids.sudo().mapped(
                                    'move_id').mapped('line_ids')
                                reconcile_ids = payment_lines.sudo().mapped(
                                    'id')

                    reconcile_lines = self.env[
                        'account.partial.reconcile'].sudo().search([
                        '|', ('credit_move_id', 'in', reconcile_ids),
                        ('debit_move_id', 'in', reconcile_ids)
                    ])
                    if reconcile_lines:
                        reconcile_lines.sudo().unlink()
                    move.mapped('line_ids.analytic_line_ids').sudo().unlink()

                    move_line_ids.sudo().write({'parent_state': 'draft'})
                    move.sudo().write({'state': 'draft'})

                    if payments:
                        payment_ids = payments
                        payment_ids.sudo().mapped('move_id').write(
                            {'state': 'draft'})
                        payment_ids.sudo().mapped('move_id').mapped(
                            'line_ids').sudo().write({'parent_state': 'draft'})
                        payment_ids.sudo().mapped('move_id').mapped(
                            'line_ids').sudo().unlink()

                        if self.company_id.operation_type == 'cancel':
                            payment_ids.sudo().write({'state': 'cancel'})

                if self.company_id.operation_type == 'cancel':
                    self.mapped('invoice_ids').sudo().button_cancel()

        if self.company_id.operation_type == 'cancel':
            self.sudo().write({'state': 'cancel'})
            return {
                'name': 'Quotations',
                'type': 'ir.actions.act_window',
                'res_model': 'sale.order',
                'view_type': 'form',
                'view_mode': 'tree,kanban,form,calendar,pivot,graph,activity',
                'target': 'current',
                'context': {
                    'search_default_my_quotation': 1
                }
            }


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    reverse_picking_id = fields.Many2one('stock.picking', string='Reverse picking',
                                         help="Hidden field to relate with the reverse stock picking.")
