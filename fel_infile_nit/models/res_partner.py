# -*- coding: utf-8 -*-

from odoo import api, fields, models
import logging

import requests

class Partner(models.Model):
    _inherit = "res.partner"

    def buscar_datos_sat(self):
        url = 'https://consultareceptores.feel.com.gt/rest/action'
        headers = {'Content-Type': 'application/json'}
        company_id = self.env.company
        payload = {
            'emisor_codigo': company_id.usuario_fel,
            'emisor_clave': company_id.clave_fel,
            'nit_consulta': self.vat.replace('-','')
        }

        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()  # Lanza una excepción para códigos de estado HTTP 4xx/5xx
            resultado = response.json()
            self.nombre_facturacion_fel = resultado.get("nombre")
            return response.json()
        except requests.exceptions.RequestException as e:
            raise e
