from odoo import api, fields, models, _


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    sequence_in = fields.Char(string="Sequence In", related='order_id.sequence_in')


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    sequence_in = fields.Char(string="Sequence In", size=6, copy=False)


    def button_cancel(self):
        res = super(PurchaseOrder, self).button_cancel()
        # remove in sequence_in field
        self.sequence_in = False
        return res
