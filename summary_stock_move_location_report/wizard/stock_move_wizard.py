from odoo import models, fields, api


class SummaryStockMoveLocationWizard(models.TransientModel):
    _name = 'summary.stock.move.location.wizard'
    _description = ' Summary Stock Move Location Report'

    start_date = fields.Date(string='Start Date')
    end_date = fields.Date(string='End Date')
    source_location_id = fields.Many2one('stock.location', string="Source Location")
    destination_location_id = fields.Many2one('stock.location', string="Destination Location")

    def action_print_excel(self):
        datas = {
            'start_date': self.start_date,
            'end_date': self.end_date,
            'source_location_id': self.source_location_id.id,
            'destination_location_id': self.destination_location_id.id,
        }
        return self.env.ref('summary_stock_move_location_report.action_stock_move_location').report_action(self,
                                                                                                           data=datas)
