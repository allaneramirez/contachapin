from odoo import api, fields, models, _


class TemplateSequenceMrpOrder(models.Model):
    _name = 'template.sequence.mrp.production'
    _rec_name = "temp_mrp_sequence"
    _description = "Template Sequence Mrp Order"

    temp_mrp_sequence = fields.Char(string="Sequence In")
    temp_mrp_number = fields.Char(string="Mrp Production Number")
    temp_product_id = fields.Many2one('product.template')


class TemplateSequencePurchaseOrder(models.Model):
    _name = 'template.sequence.purchase.order'
    _rec_name = "temp_purchace_sequence"
    _description = "Template Sequence Purchase Order"

    temp_purchace_sequence = fields.Char(string="Sequence In")
    temp_purchace_number = fields.Char(string="Purchase Number")
    temp_product_id = fields.Many2one('product.template')


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    temp_sequence_in_po = fields.One2many('template.sequence.purchase.order', 'temp_product_id',
                                          string="Sequence In Purchase Order")
    temp_sequence_in_mrp = fields.One2many('template.sequence.mrp.production', 'temp_product_id',
                                           string="Sequence In Mrp Production")


class SequenceMrpOrder(models.Model):
    _name = 'sequence.mrp.production'
    _rec_name = "mrp_sequence"
    _description = "Sequence Mrp Order"

    mrp_sequence = fields.Char(string="Sequence In")
    mrp_number = fields.Char(string="Mrp Production Number")
    product_id = fields.Many2one('product.product')


class SequencePurchaseOrder(models.Model):
    _name = 'sequence.purchase.order'
    _rec_name = "purchace_sequence"
    _description = "Sequence Purchase Order"

    purchace_sequence = fields.Char(string="Sequence In")
    purchace_number = fields.Char(string="Purchase Number")
    product_id = fields.Many2one('product.product')


class ProductProduct(models.Model):
    _inherit = 'product.product'

    sequence_in_po = fields.One2many('sequence.purchase.order', 'product_id', string="Sequence  Purchase Order")
    sequence_in_mrp = fields.One2many('sequence.mrp.production', 'product_id', string="Sequence  Mrp Production")
