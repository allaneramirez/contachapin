from odoo import api, fields, models


class StockWarehouse(models.Model):
    _inherit = 'product.template'

    odoo_8_id = fields.Integer('Odoo 8 ID')


class ProductCategory(models.Model):
    _inherit = 'product.category'

    odoo_8_id = fields.Integer('Odoo 8 ID')


class basecategory(models.Model):
    _inherit = "category.principal"

    odoo_8_id = fields.Integer('Odoo 8 ID')


class item_type(models.Model):
    _inherit = 'item.type'

    odoo_8_id = fields.Integer('Odoo 8 ID')


class celebrationday(models.Model):
    _inherit = 'celebration.day'

    odoo_8_id = fields.Integer('Odoo 8 ID')


class animalorcharacter(models.Model):
    _inherit = 'animal.character'

    odoo_8_id = fields.Integer('Odoo 8 ID')


class forgedsteel(models.Model):
    _inherit = 'forged.steel'

    odoo_8_id = fields.Integer('Odoo 8 ID')


class extradecoration(models.Model):
    _inherit = 'extra.decoration'

    odoo_8_id = fields.Integer('Odoo 8 ID')


class productmaterial(models.Model):
    _inherit = 'product.materials'

    odoo_8_id = fields.Integer('Odoo 8 ID')


class productcolor(models.Model):
    _inherit = 'product.colors'

    odoo_8_id = fields.Integer('Odoo 8 ID')
