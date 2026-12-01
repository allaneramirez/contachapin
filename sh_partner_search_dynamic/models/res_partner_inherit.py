# -*- coding: utf-8 -*-
# Part of Softhealer Technologies.
from odoo import api, models


class ResPartner(models.Model):
    _inherit = 'res.partner'
    
    @api.model
    def name_search(self, name, args=None, operator='ilike', limit=100):
        search_domain = [('name', operator, name)]
        search_domain_or = []
        partner_dynamic_fields = self.env.user.company_id.partner_dynamic_fields
        for data in partner_dynamic_fields:
            domain_tuple = (data.name, operator, name)            
            search_domain_or.append("|")
            search_domain.append(domain_tuple)
        final_domain = search_domain_or+search_domain
        partners = self.search(final_domain)
        return partners.name_get()
