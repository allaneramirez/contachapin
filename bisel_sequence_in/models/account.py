from odoo import api, fields, models, _


class AccountMove(models.Model):
    _inherit = 'account.move'

    sequence_in = fields.Char(string="Sequence In")

    @api.model
    def create(self, vals):
        po_sequence_in = ""
        if vals and vals.get('invoice_origin'):
            po_id = self.env['purchase.order'].search([('name', '=', vals.get('invoice_origin'))])
            if po_id:
                for po in po_id:
                    po_sequence_in = po.sequence_in
        res = super(AccountMove, self).create(vals)
        res.sequence_in = po_sequence_in
        return res
