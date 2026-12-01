# -*- coding: utf-8 -*-
# Part of AppJetty. See LICENSE file for full copyright and licensing details.

from odoo import models, _
from odoo.http import request


class Website(models.Model):
    _inherit = 'website'

    # For product tags feature
    def get_product_tags(self):

        final_string = request.httprequest.query_string.decode('utf-8')
        product_tags = self.env['biztech.product.tags'].sudo().search([])
        sort_value = list(filter(lambda x: 'tag' in x, final_string.split('&')))
        list_final_string = []
        for rec in product_tags:
            if sort_value:
                list_final_string.append(
                    (rec, request.httprequest.base_url + final_string.replace(sort_value[0], '?tag=' + str(rec.id))))
            else:
                list_final_string.append(
                    (rec, request.httprequest.base_url + '?tag=' + str(rec.id) + '&' + final_string))
        return list_final_string
