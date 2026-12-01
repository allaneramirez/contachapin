# -*- coding: utf-8 -*-
# Copyright (C) Softhealer Technologies.

from odoo import models, fields, _
from odoo.exceptions import UserError
from odoo.tools.misc import get_lang


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    sh_sale_barcode_scanner_is_last_scanned = fields.Boolean(
        string="Last Scanned?")


class SaleOrder(models.Model):
    _name = "sale.order"
    _inherit = ["barcodes.barcode_events_mixin", "sale.order"]

    def _sh_sale_barcode_get_display_price(self, new_order_line):
        if self.pricelist_id and self.partner_id:
            product = new_order_line.product_id.with_context(
                lang=get_lang(self.env, self.partner_id.lang).code,
                partner=self.partner_id,
                quantity=new_order_line.product_uom_qty,
                date=self.date_order,
                pricelist=self.pricelist_id.id,
                uom=new_order_line.product_uom.id
            )

            no_variant_attributes_price_extra = [
                ptav.price_extra for ptav in new_order_line.product_no_variant_attribute_value_ids.filtered(
                    lambda ptav:
                        ptav.price_extra and
                        ptav not in product.product_template_attribute_value_ids
                )
            ]
            if no_variant_attributes_price_extra:
                product = product.with_context(
                    no_variant_attributes_price_extra=tuple(
                        no_variant_attributes_price_extra)
                )

            if self.pricelist_id.discount_policy == 'with_discount':
                return product.with_context(pricelist=self.pricelist_id.id).price

            product_context = dict(self.env.context, partner_id=self.partner_id.id,
                                   date=self.date_order, uom=new_order_line.product_uom.id)

            final_price, rule_id = self.pricelist_id.with_context(product_context).get_product_price_rule(
                product or new_order_line.product_id, new_order_line.product_uom_qty or 1.0, self.partner_id)
            base_price, currency = new_order_line.with_context(product_context)._get_real_price_currency(
                product, rule_id, new_order_line.product_uom_qty, new_order_line.product_uom, self.pricelist_id.id)
            if currency != self.pricelist_id.currency_id:
                base_price = currency._convert(
                    base_price, self.pricelist_id.currency_id,
                    self.company_id or self.env.company, self.date_order or fields.Date.today())
            # negative discounts (= surcharge) are included in the display price
            return max(base_price, final_price)

        return new_order_line.product_id.lst_price

    def _add_product(self, barcode):

        is_last_scanned = False
        sequence = 0
        warm_sound_code = ""

        if self.env.user.company_id.sudo().sh_sale_barcode_scanner_last_scanned_color:
            is_last_scanned = True

        if self.env.user.company_id.sudo().sh_sale_barcode_scanner_move_to_top:
            sequence = -1

        if self.env.user.company_id.sudo().sh_sale_barcode_scanner_warn_sound:
            warm_sound_code = "SH_BARCODE_SCANNER_"

        if self.env.user.company_id.sudo().sh_sale_barcode_scanner_auto_close_popup:
            warm_sound_code += "AUTO_CLOSE_AFTER_" + \
                str(self.env.user.company_id.sudo(
                ).sh_sale_barcode_scanner_auto_close_popup) + "_MS&"

        # step 1 make sure order in proper state.
        if self and self.state in ["cancel", "done"]:
            selections = self.fields_get()["state"]["selection"]
            value = next((v[1] for v in selections if v[0]
                          == self.state), self.state)
            raise UserError(
                _(warm_sound_code + "You can not scan item in %s state.") % (value))

        # step 2 increaset product qty by 1 if product not in order line than create new order line.
        elif self:

            self.order_line.update({
                'sh_sale_barcode_scanner_is_last_scanned': False,
                'sequence': 0,
            })

            search_lines = False
            domain = []
            if self.env.user.company_id.sudo().sh_sale_barcode_scanner_type == "barcode":
                search_lines = self.order_line.filtered(
                    lambda ol: ol.product_id.barcode == barcode)
                domain = [("barcode", "=", barcode)]

            elif self.env.user.company_id.sudo().sh_sale_barcode_scanner_type == "int_ref":
                search_lines = self.order_line.filtered(
                    lambda ol: ol.product_id.default_code == barcode)
                domain = [("default_code", "=", barcode)]

            elif self.env.user.company_id.sudo().sh_sale_barcode_scanner_type == "sh_qr_code":
                search_lines = self.order_line.filtered(
                    lambda ol: ol.product_id.sh_qr_code == barcode)
                domain = [("sh_qr_code", "=", barcode)]

            elif self.env.user.company_id.sudo().sh_sale_barcode_scanner_type == "all":
                search_lines = self.order_line.filtered(lambda ol: ol.product_id.barcode == barcode or
                                                        ol.product_id.default_code == barcode or
                                                        ol.product_id.sh_qr_code == barcode
                                                        )
                domain = ["|", "|",

                          ("default_code", "=", barcode),
                          ("barcode", "=", barcode),
                          ("sh_qr_code", "=", barcode)

                          ]
            if search_lines:
                for line in search_lines:
                    line.product_uom_qty += 1
                    line.sh_sale_barcode_scanner_is_last_scanned = is_last_scanned
                    line.sequence = sequence
                    # force compute uom and prices
                    line.product_id_change()
                    line.product_uom_change()
                    line._onchange_discount()
                    break
            else:
                search_product = self.env["product.product"].search(
                    domain, limit=1)
                if search_product:
                    vals = {
                        'product_id': search_product.id,
                        'name': search_product.name,
                        'product_uom': search_product.uom_id.id,
                        'product_uom_qty': 1,
                        'price_unit': search_product.lst_price,
                        'sh_sale_barcode_scanner_is_last_scanned': is_last_scanned,
                        'sequence': sequence,
                    }
                    if search_product.uom_id:
                        vals.update({
                            "product_uom": search_product.uom_id.id,
                        })
                    new_order_line = self.order_line.new(vals)
                    # --------------------------------
                    # TO GET UNIT PRICE FROM PRICELIST AND CUSTOMER SELECTED.
                    new_order_line.price_unit = self._sh_sale_barcode_get_display_price(
                        new_order_line)
                    # --------------------------------
                    # TO GET UNIT PRICE FROM PRICELIST AND CUSTOMER SELECTED.

                    # force compute uom and prices
                    new_order_line.product_id_change()
                    new_order_line.product_uom_change()
                    new_order_line._onchange_discount()
                    self.order_line += new_order_line

                    # ==========================================================================
                    # To Apply Discount
                    # ==========================================================================
                    if (new_order_line and new_order_line.product_id and new_order_line.product_uom and
                            self.partner_id and self.pricelist_id and
                            self.pricelist_id.discount_policy == 'without_discount' and
                            self.env.user.has_group('product.group_discount_per_so_line')):

                        new_order_line.discount = 0.0
                        product = new_order_line.product_id.with_context(
                            lang=self.partner_id.lang,
                            partner=self.partner_id,
                            quantity=new_order_line.product_uom_qty,
                            date=self.date_order,
                            pricelist=self.pricelist_id.id,
                            uom=new_order_line.product_uom.id,
                            fiscal_position=self.env.context.get(
                                'fiscal_position')
                        )

                        product_context = dict(self.env.context, partner_id=self.partner_id.id,
                                               date=self.date_order, uom=new_order_line.product_uom.id)

                        price, rule_id = self.pricelist_id.with_context(product_context).get_product_price_rule(
                            new_order_line.product_id, new_order_line.product_uom_qty or 1.0, self.partner_id)
                        new_list_price, currency = new_order_line.with_context(product_context)._get_real_price_currency(
                            product, rule_id, new_order_line.product_uom_qty, new_order_line.product_uom, self.pricelist_id.id)

                        if new_list_price != 0:
                            if self.pricelist_id.currency_id != currency:
                                # we need new_list_price in the same currency as price, which is in the SO's pricelist's currency
                                new_list_price = currency._convert(
                                    new_list_price, self.pricelist_id.currency_id,
                                    self.company_id or self.env.company, self.date_order or fields.Date.today())
                            discount = (new_list_price - price) / \
                                new_list_price * 100
                            if (discount > 0 and new_list_price > 0) or (discount < 0 and new_list_price < 0):
                                new_order_line.discount = discount

                    # ==========================================================================
                    # To Apply Discount
                    # ==========================================================================
                else:
                    raise UserError(
                        _(warm_sound_code + "Scanned Internal Reference/Barcode not exist in any product!"))

    def on_barcode_scanned(self, barcode):
        self._add_product(barcode)
