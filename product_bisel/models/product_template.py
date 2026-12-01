# Copyright 2022 Allan Ramirez, Exetic Soluciona
# License AGPL-3.0 or later (http=//www.gnu.org/licenses/agpl.html).

from odoo import api, fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

  
    index= fields.Boolean(string='Index', default=False)

    concordance= fields.Boolean(string='Concordance', default=False)

    isbn= fields.Char('ISBN')

    author= fields.Char('Author', translate=True)

    material= fields.Char('Materiales')
    number_pages= fields.Integer('Page Number')

    verse= fields.Char('Verse',translate=True)

    size= fields.Selection([('mini_bolsillo','Small Pocket'),
                                    ('pequena','Small'),
                                    ('mediana','Medium'),
                                    ('grande','Big'),
                                    ('gigante','Giant')], string='Size')

    religion= fields.Selection([('evangelico','Evangelical'),
                                    ('catolico','Catholic')], string='Denomination')

    cover_type= fields.Selection([('pasta_dura','Hard Cover'),
				    ('pasta_suave','Soft Cover'),
				    ('piel','Leather'),
                                    ('imitacion_piel','Imitation Leather'),
                                    ('carton','Carton')], string='Cover type')

    clasp_type= fields.Selection([('ziper','Ziper'),
                                    ('velcro','Velcro'),
                                    ('broche','Clip')], string='Clasp Type')

    font_size= fields.Selection([('5_5','5.5 pt'),
                                    ('6_35','6.35 pt'),
                                    ('7_19','7.19 pt'),
                                    ('7_22','7.22 pt'),
                                    ('7_5','7.5 pt'),
                                    ('8','8 pt'),
                                    ('8_8','8.8 pt'),
                                    ('10_2','10.2 pt'),
                                    ('12_5','12.5 pt'),
                                    ('12_8','12.8 pt'),
                                    ('14','14 pt')], string='Font Size')

    clasification= fields.Selection([('estudio','Study'),
                                    ('referencia','Reference'),
                                    ('bilingue','Bilingual'),
                                    ('apuntes','Notes'),
                                    ('evangelismo','Evangelism'),
                                    ('pulpito','Púlpit'),
                                    ('paralela','Paralell'),
                                    ('devocional','Devotional'),
                                    ('letragrande','Big Print'),
                                    ('letragigante','Giant Print'),
                                    ('letrasuper','Super Giant Print')], string='Clasificatión', translate=True)
        
    bible_gender= fields.Selection([('caballero','Gentleman'),
                                    ('dama','Lady'),
                                    ('joven','Young'),
                                    ('ninos','Kids')], string='Gender')

    #website_especs = fields.Char(String="Especifications", readonly=True,
    #                               compute="_concatenate_specs", store=True
    #                               )
