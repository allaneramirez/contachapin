from odoo import api, fields, models, _


class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    sequence_in = fields.Char(string="Sequence In", size=6, copy=False)


    def action_cancel(self):
        res = super(MrpProduction, self).action_cancel()
        self.sequence_in = False
        return res
