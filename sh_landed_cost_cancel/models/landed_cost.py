# -*- coding: utf-8 -*-
# Copyright (C) Softhealer Technologies.

from odoo import models
from odoo.tools.float_utils import float_is_zero


class LandedCost(models.Model):
    _inherit = 'stock.landed.cost'

    # For Update standard price on LAnded Cost Cancellation
    def update_standard_price(self):
        for cost in self:
            for line in cost.valuation_adjustment_lines.filtered(lambda line: line.move_id):

                product = line.move_id.product_id

                if product.valuation != "real_time":
                    continue

                if product.cost_method == 'average':
                    new_price = line.additional_landed_cost / product.quantity_svl
                    if new_price < 0:
                        new_price = -(new_price)
                    if new_price > 0:
                        product.standard_price = product.standard_price - new_price
                    else:
                        return

    def action_landed_cost_cancel(self):
        self.update_standard_price()

        for rec in self:
            if rec.sudo().mapped('account_move_id'):
                move = rec.sudo().mapped('account_move_id')
                move_line_ids = move.sudo().mapped('line_ids')
                reconcile_ids = []
                if move_line_ids:
                    reconcile_ids = move_line_ids.sudo().mapped('id')
                reconcile_lines = self.env['account.partial.reconcile'].sudo().search(
                    ['|', ('credit_move_id', 'in', reconcile_ids), ('debit_move_id', 'in', reconcile_ids)])
                if reconcile_lines:
                    reconcile_lines.sudo().unlink()
                move.mapped('line_ids.analytic_line_ids').sudo().unlink()
                move.sudo().write({'state': 'draft', 'name': '/'})
                move.sudo().with_context({'force_delete': True}).unlink()

            if rec.mapped('valuation_adjustment_lines'):
                rec.mapped('valuation_adjustment_lines').sudo().unlink()

            if rec.mapped('stock_valuation_layer_ids'):
                rec.mapped('stock_valuation_layer_ids').sudo().unlink()

            rec.sudo().write({'state': 'cancel'})

    def action_landed_cost_cancel_draft(self):
        self.update_standard_price()
        for rec in self:
            if rec.sudo().mapped('account_move_id'):
                move = rec.sudo().mapped('account_move_id')
                move_line_ids = move.sudo().mapped('line_ids')
                reconcile_ids = []
                if move_line_ids:
                    reconcile_ids = move_line_ids.sudo().mapped('id')
                reconcile_lines = self.env['account.partial.reconcile'].sudo().search(
                    ['|', ('credit_move_id', 'in', reconcile_ids), ('debit_move_id', 'in', reconcile_ids)])
                if reconcile_lines:
                    reconcile_lines.sudo().unlink()
                move.mapped('line_ids.analytic_line_ids').sudo().unlink()
                move.sudo().write({'state': 'draft', 'name': '/'})
                move.sudo().with_context({'force_delete': True}).unlink()

            if rec.mapped('valuation_adjustment_lines'):
                rec.mapped('valuation_adjustment_lines').sudo().unlink()

            if rec.mapped('stock_valuation_layer_ids'):
                rec.mapped('stock_valuation_layer_ids').sudo().unlink()

            rec.sudo().write({'state': 'draft'})

    def action_landed_cost_cancel_delete(self):
        self.update_standard_price()

        for rec in self:
            if rec.sudo().mapped('account_move_id'):
                move = rec.sudo().mapped('account_move_id')
                move_line_ids = move.sudo().mapped('line_ids')
                reconcile_ids = []
                if move_line_ids:
                    reconcile_ids = move_line_ids.sudo().mapped('id')
                reconcile_lines = self.env['account.partial.reconcile'].sudo().search(
                    ['|', ('credit_move_id', 'in', reconcile_ids), ('debit_move_id', 'in', reconcile_ids)])
                if reconcile_lines:
                    reconcile_lines.sudo().unlink()
                move.mapped('line_ids.analytic_line_ids').sudo().unlink()
                move.sudo().write({'state': 'draft', 'name': '/'})
                move.sudo().with_context({'force_delete': True}).unlink()

            if rec.mapped('valuation_adjustment_lines'):
                rec.mapped('valuation_adjustment_lines').sudo().unlink()

            if rec.mapped('stock_valuation_layer_ids'):
                rec.mapped('stock_valuation_layer_ids').sudo().unlink()

            rec.sudo().write({'state': 'cancel'})

        for rec in self:
            rec.sudo().unlink()

    def sh_cancel(self):

        self.update_standard_price()

        if self.sudo().mapped('account_move_id'):

            move = self.sudo().mapped('account_move_id')
            move_line_ids = move.sudo().mapped('line_ids')
            reconcile_ids = []
            if move_line_ids:
                reconcile_ids = move_line_ids.sudo().mapped('id')
            reconcile_lines = self.env['account.partial.reconcile'].sudo().search(
                ['|', ('credit_move_id', 'in', reconcile_ids), ('debit_move_id', 'in', reconcile_ids)])
            if reconcile_lines:
                reconcile_lines.sudo().unlink()

            move.mapped('line_ids.analytic_line_ids').sudo().unlink()
            move.sudo().write({'state': 'draft', 'name': '/'})
            move.sudo().with_context({'force_delete': True}).unlink()

        if self.mapped('valuation_adjustment_lines'):
            self.mapped('valuation_adjustment_lines').sudo().unlink()

        if self.mapped('stock_valuation_layer_ids'):
            self.mapped('stock_valuation_layer_ids').sudo().unlink()

        if self.company_id.landed_cost_operation_type == 'cancel':
            self.sudo().write({'state': 'cancel'})
        elif self.company_id.landed_cost_operation_type == 'cancel_draft':
            self.sudo().write({'state': 'draft'})
        elif self.company_id.landed_cost_operation_type == 'cancel_delete':
            self.sudo().write({'state': 'cancel'})
            self.sudo().unlink()

            return {
                'name': 'Landed Costs',
                'type': 'ir.actions.act_window',
                'res_model': 'stock.landed.cost',
                'view_type': 'form',
                'view_mode': 'tree,form',
                'target': 'current',
            }
