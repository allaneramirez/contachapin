from odoo import models, fields, api


class basecategory(models.Model):
    _name = 'category.principal'

    name = fields.Char('Principal Category')
    code = fields.Char('Code')


class item_type(models.Model):
    _name = 'item.type'

    name = fields.Char('Item type')


class celebrationday(models.Model):
    _name = 'celebration.day'

    name = fields.Char('Celebration day')


class animalorcharacter(models.Model):
    _name = 'animal.character'

    name = fields.Char('Character or animal')


class forgedsteel(models.Model):
    _name = 'forged.steel'

    name = fields.Char('Forja')


class extradecoration(models.Model):
    _name = 'extra.decoration'

    name = fields.Char('Decoracion Extra')


class productmaterial(models.Model):
    _name = 'product.materials'

    name = fields.Char('Product Material Name')


class productcolor(models.Model):
    _name = 'product.colors'

    name = fields.Char('Color')


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    principal_category_id = fields.Many2one(
        'category.principal',
        string='Principal Category',
        help='Select Principal Category'
    )

    principal_item_id = fields.Many2one(
        'item.type',
        string='Item type',
        help='Select Item type'
    )

    celebration_day_id = fields.Many2one(
        'celebration.day',
        string='Celebration day',
        help='Select Celebration day'
    )

    placement = fields.Selection(string='Placement', selection=[('colgar', 'Colgar'), ('sobreponer', 'Sobreponer')])

    animal_id = fields.Many2one(
        'animal.character',
        string='Character or animal',
        help='Select character or animal'
    )

    moulding = fields.Selection(string='Moulding',
                                selection=[('pecho_paloma', 'Pecho de paloma'),
                                           ('redondo', 'Redondo'),
                                           ('cuadrado', 'Cuadrado')])

    hanger_type = fields.Selection(string='Hanger Type', selection=[('alambre', 'Alambre'),
                                                                    ('liston', 'Liston'),
                                                                    ('armella', 'Armellas'),
                                                                    ('triangulo', 'Triangulo'),
                                                                    ('forja', 'Forja')])

    forged_steel_id = fields.Many2many('forged.steel', 'forged_steel_rel', 'product_id', 'material_id')

    style = fields.Selection(string='Style', selection=[('cuadrado', 'Cuadrado'),
                                                        ('triangular', 'Triangular'),
                                                        ('rectangular', 'Rectangular'),
                                                        ('ovalado', 'Ovalado'),
                                                        ('trapezoidal', 'Trapezoidal')])

    chrome_type = fields.Selection(string='Chrome Type', selection=[('papel', 'Papel'),
                                                                    ('cartulina', 'Cartulina'),
                                                                    ('tela_plazo', 'Tela Plazo'),
                                                                    ('back_light', 'Back Light'),
                                                                    ('texcote', 'Texcoté'),
                                                                    ('autoadhesivo', 'Autoadhesivo')
                                                                    ])

    extra_decoration_id = fields.Many2one(
        'extra.decoration',
        string='Extra decoration',
        help='Select extra decoration'
    )

    materials_ids = fields.Many2many('product.materials', 'product_material_rel', 'product_id', 'material_id')

    color_ids = fields.Many2many('product.colors', 'product_color_rel', 'product_id', 'color_id')

    index = fields.Boolean(string='Index', default=False)

    concordance = fields.Boolean(string='Concordance', default=False)

    isbn = fields.Char('ISBN')

    author = fields.Char('Author', translate=True)

    material = fields.Char('Materiales')
    number_pages = fields.Integer('Page Number')

    verse = fields.Char('Verse', translate=True)

    size = fields.Selection([('mini_bolsillo', 'Small Pocket'),
                             ('pequena', 'Small'),
                             ('mediana', 'Medium'),
                             ('grande', 'Big'),
                             ('gigante', 'Giant')], string='Size')

    religion = fields.Selection([('evangelico', 'Evangelical'),
                                 ('catolico', 'Catholic')], string='Denomination')

    cover_type = fields.Selection([('pasta_dura', 'Hard Cover'),
                                   ('pasta_suave', 'Soft Cover'),
                                   ('piel', 'Leather'),
                                   ('imitacion_piel', 'Imitation Leather'),
                                   ('carton', 'Carton')], string='Cover type')

    clasp_type = fields.Selection([('ziper', 'Ziper'),
                                   ('velcro', 'Velcro'),
                                   ('broche', 'Clip')], string='Clasp Type')

    font_size = fields.Selection([('5_5', '5.5 pt'),
                                  ('6_35', '6.35 pt'),
                                  ('7_1', '7.1 pt'),
                                  ('7_19', '7.19 pt'),
                                  ('7_22', '7.22 pt'),
                                  ('7_5', '7.5 pt'),
                                  ('8', '8 pt'),
                                  ('8_24', '8.24 pt'),
                                  ('8_3', '8.3 pt'),
                                  ('8_8', '8.71 pt'),
                                  ('8_8', '8.8 pt'),
                                  ('10_2', '10.2 pt'),
                                  ('10_8', '10.8 pt'),
                                  ('12_5', '12.5 pt'),
                                  ('12_8', '12.8 pt'),
                                  ('19', '19 pt'),
                                  ], string='Font Size')

    clasification = fields.Selection([('estudio', 'Study'),
                                      ('referencia', 'Reference'),
                                      ('bilingue', 'Bilingual'),
                                      ('apuntes', 'Notes'),
                                      ('evangelismo', 'Evangelism'),
                                      ('pulpito', 'Púlpit'),
                                      ('paralela', 'Paralell'),
                                      ('devocional', 'Devotional'),
                                      ('letragrande', 'Big Print'),
                                      ('letragigante', 'Giant Print'),
                                      ('letrasuper', 'Super Giant Print'),
                                      ('ilustrar', 'Ilustrar')], string='Clasificatión', translate=True)

    bible_gender = fields.Selection([('caballero', 'Gentleman'),
                                     ('dama', 'Lady'),
                                     ('joven', 'Young'),
                                     ('ninos', 'Kids')], string='Gender')

    state = fields.Selection([
        ('normal', 'Normal'),
        ('discontinued', 'Discontinued'),
        ('renovation', 'Renovation')
    ], string='Product State', default='normal')
