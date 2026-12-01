from odoo import fields, models, api, _


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    sequence_in = fields.Char(string="Sequence In")

    @api.model
    def create(self, vals):
        po_sequence_in = ""
        if vals and vals.get('origin'):
            po_id = self.env['purchase.order'].search([('name', '=', vals.get('origin'))])
            if po_id:
                for po in po_id:
                    po_sequence_in = po.sequence_in
        res = super(StockPicking, self).create(vals)
        res.sequence_in = po_sequence_in
        return res


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    sequence_in = fields.Char(string="Sequence In")

