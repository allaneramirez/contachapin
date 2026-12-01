# -*- encoding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError, ValidationError
import logging

class ResPartner(models.Model):
    _inherit = "res.partner"

    cui = fields.Char(string="CUI")
    no_validar_nit = fields.Boolean(string="No validar NIT")
    pequenio_contribuyente = fields.Boolean(string="Pequeño Contribuyente")

    @api.constrains('vat')
    def _validar_nit(self):
        for p in self:
            if p.vat == 'CF' or p.vat == 'C/F' or not p.vat:
                return True

            if p.country_id and p.country_id.code != 'GT':
                return True

            if p.no_validar_nit:
                return True

            if p.company_id and p.company_id.country_id and p.company_id.country_id.code != 'GT':
                return True

            # Si es un CUI no validarlo
            if len(p.vat) > 9:
                return True

            # No validar NIT si el partner fue creado desde un sitio web,
            # para evitar errores
            if 'website_id' in p.env.context:
                return True

            nit = p.vat.replace('-', '')
            verificador = nit[-1]
            if verificador == 'K':
                verificador = '10'
            secuencia = nit[:-1]

            total = 0
            i = 2
            for c in secuencia[::-1]:
                total += int(c) * i
                i += 1

            resultante = (11 - (total % 11)) % 11

            if str(resultante) != verificador:
                raise ValidationError("El NIT " + p.vat + " no es correcto (según lineamientos de la SAT)")

    @api.constrains('vat')
    def _validar_duplicado(self):
        for p in self:
            # No validar NIT si el partner fue creado desde un sitio web, para evitar errores
            if p.no_validar_nit:
                return True

            if 'website_id' in p.env.context:
                return True

            if not p.parent_id and p.vat and p.vat != 'CF' and p.vat != 'C/F' and not p.no_validar_nit:
                repetidos = p.search([('vat','=',p.vat), ('id','!=',p.id), ('parent_id','=',False)])
                if len(repetidos) > 0:
                    raise ValidationError("El NIT " + p.vat + " ya existe")


#Exetic Soluciona Agregamos búsqueda por NIT, CUI, telefono, mobil e email desde el campo de nombre.
    @api.model
    def name_search(self, name, args=None, operator='ilike', limit=100):
        if not args:
            args = []
        if name:
            domain = ['|', '|', ('phone', operator, name),
                      ('mobile', operator, name), ('cui', operator, name)
                      ]
            partners = self.search(domain + args, limit=limit, )
            res = partners.name_get()
            if limit:
                limit_rest = limit - len(partners)
            else:
                limit_rest = limit
            if limit_rest or not limit:
                args += [('id', 'not in', partners.ids)]
                res += super().name_search(
                    name, args=args, operator=operator, limit=limit_rest)
            return res
        return super().name_search(
            name, args=args, operator=operator, limit=limit
        )