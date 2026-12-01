from odoo import models, fields, api
from datetime import datetime, timedelta

class PurchaseAnalysisWizard(models.TransientModel):
    _name = 'purchase.analysis.wizard'
    _description = 'Purchase Analysis Wizard'

    from_date = fields.Date(string='From Date')
    to_date = fields.Date(string='To Date', default=datetime.now(), readline=True)

    product_id = fields.Many2one('product.product', string="Product")
    product_categ_id = fields.Many2one('product.category', string="Product Category")
    default_code = fields.Char(string="Default Code")
    supplier_name = fields.Many2one('product.supplierinfo', string="Supplier Name")

    dias_abastecer = fields.Integer(string='Días')

    def action_print_excel(self):
        datas = {
            'from_date': self.from_date,
            'to_date': self.to_date,
            'product_id': self.product_id.id,
            'product_categ_id': self.product_categ_id.id,
            'default_code': self.default_code,
            'supplier_name': self.supplier_name.id,
            'dias_abastecer': self.dias_abastecer,
        }
        return self.env.ref('purchase_analysis_report.action_purchase_analysis').report_action(self, data=datas)