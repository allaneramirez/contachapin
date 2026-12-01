# coding: utf-8
from hashlib import sha1
import logging
import urllib
from urllib.parse import urlparse
import random
import hashlib
import werkzeug
import json
import requests
from docutils.nodes import header

from odoo.addons.payment.models.payment_acquirer import ValidationError
from odoo.addons.payment_qpay.controllers.main import QPAYController
from odoo import fields, models, api, _
from odoo.tools.float_utils import float_compare
from odoo.exceptions import UserError, ValidationError

_logger = logging.getLogger(__name__)


class AcquirerQPAY(models.Model):
    _inherit = 'payment.acquirer'

    provider = fields.Selection(selection_add=[('qpay', 'QPAY')], ondelete={'qpay': 'set default'})
    qpay_login = fields.Char('Login ID', groups='base.group_user')
    qpay_key_id = fields.Char('Key ID', groups='base.group_user')
    qpay_key_text = fields.Char('Key Text', groups='base.group_user')
    _qpay_redirect_url = fields.Char('', invisible=True)

    @api.model
    def _get_qpay_urls(self):
        print('_get_qpay_urls')
        base_url = self.env['ir.config_parameter'].get_param('web.base.url')
        if self.state == 'enabled':  # prod
            return {
                'web_url': self._qpay_redirect_url,
                'rest_url': 'https://payments.qpaypro.com/checkout/register_transaction_store',
                'url_orgin': base_url,
                "web_pay_url": 'https://payments.qpaypro.com/checkout/store'
            }
        else:
            return {
                'web_url': self._qpay_redirect_url,
                'rest_url': 'https://sandboxpayments.qpaypro.com/checkout/register_transaction_store',
                'url_orgin': 'https://sandbox.qpaypro.com/',
                'web_pay_url': 'https://sandboxpayments.qpaypro.com/checkout/store'
            }

    def _set_redirect_url(self, values):

        x_login = values['qpay_login']
        x_api_key = values['qpay_key_id']
        if self.state != 'enabled':  # prod
            x_login = 'visanetgt_qpay'
            x_api_key = '88888888888'
        print(x_login, x_api_key, "x_loginxxxx")

        # Asegúrate de que 'qpay_products' sea una lista y luego conviértela a una cadena JSON doblemente codificada
        products_list = values.get('qpay_products', [])
        products_json = json.dumps(products_list)

        # Codificarlo nuevamente como una cadena
        products_as_string = json.dumps(products_json)
        #products_as_string = json.dumps(products_list)
        print(products_as_string, "products_as_string!!", type(products_as_string))

        totalAmount = values['qpay_amount']
        payload = {
            "x_login": x_login,
            "x_api_key": x_api_key,
            "x_amount": totalAmount,  # values['qpay_amount'],
            "x_currency_code": values['qpay_currency_code'],
            "x_first_name": values['billing_partner_first_name'],
            "x_last_name": values['billing_partner_last_name'],
            "x_phone": values['billing_partner_phone'],
            "x_ship_to_address": values['billing_partner_address'],
            "x_ship_to_city": values['billing_partner_city'],
            "x_ship_to_country": values['billing_partner_country'].name,
            "x_ship_to_state": values['billing_partner_state'].name,
            "x_ship_to_zip": values['billing_partner_zip'],
            "x_ship_to_phone": values['billing_partner_phone'],
            "x_company": "C/F",
            "x_address": values['partner_address'],
            "x_city": values['partner_city'],
            "x_country": values['partner_country'].name,
            "x_state": values['partner_state'].name,
            "x_freight": "",
            "x_zip": values['partner_zip'],
            "x_email": values['partner_email'],
            "x_description": values['reference'],
            'x_reference': values['reference'],
            "x_invoice_num": values['reference'],
            "x_url_cancel": values['qpay_url_cancel'],
            "x_relay_url": "https://grupobisel.com",
            "x_type": "AUTH_ONLY",
            "x_method": "CC",
            "x_visacuotas": "no",
            "products": products_list,
            'taxes': '0',
            "http_origin": values['qpay_url_origin'],
            "origen": "PLUGIN",
        }

        base_api = self._get_qpay_urls()['rest_url']

        headers = {
            'Content-Type': 'application/json'
        }

        payloadstr = json.dumps(payload)
        print(payloadstr,"payload!!")

        logging.warning("payload>>>>>>>>>>>")
        logging.warning(payload)

        r = requests.post(base_api,  json=payload, timeout=10)
        print(r.text, "text!!!", r.json)
        print( "status!!", r.status_code)

        return r.text.encode('ascii', 'ignore').decode("ascii")
        # return 'token'

    def _get_full_redirect_url(self, token):
        print("_get_full_redirect_url")
        full_url = "https://payments.qpaypro.com/checkout/store"  # ?token={0}".format(token.strip())
        if self.state != 'enabled':  # prod
            full_url = "https://sandboxpayments.qpaypro.com/checkout/register_transaction_store"  # ?token={0}".format(token.strip())

        # logging.warning("_get_full_redirect_url>>>>>full_url>>>>>>>")
        # logging.warning(full_url)

        return full_url

    # @api.model
    def qpay_form_generate_values(self, values):
        print("qpay_form_generate_values")
        self.ensure_one()
        reference = values['reference']
        acquirer = self.browse(self.id)
        base_url = self.env['ir.config_parameter'].get_param('web.base.url')

        # Datos de las lineas del pedido
        products = ""
        # _logger.warning("values>>>>>>>>")
        # _logger.warning(values)

        if reference != '/':
            order_obj = self.env['sale.order']
            order_line = self.env['sale.order.line']
            references = reference.split('-')
            order_sale = order_obj.search([('name', '=', references[0])])
            for linea in order_sale.order_line:

                subtotal = linea.product_uom_qty * linea.price_unit
                product = "{0},{1},,{2},{3},{4}".format(
                    linea.product_id.name.encode('ascii', 'ignore').decode("ascii").replace('|', '').replace(',', ''),
                    linea.product_uom.name, int(linea.product_uom_qty), f"{linea.price_unit:.2f}", f"{subtotal:.2f}")
                # logging.warning(product)
                if products != "":
                    products = "{0}|{1}".format(products, product)
                else:
                    products = "{0}|".format(product)

            lines = products.split('|')
            products_detail = []
            for line in lines:
                if line != "":
                    datos = line.split(',')
                    products_detail.append(datos)

            # logging.warning("products_detail>>>>>>>>>><")
            # logging.warning(products_detail)

        # / Datos del las lines del pedido

        # Datos de la URL
        if acquirer.state == 'test':
            base_url = self.env['ir.config_parameter'].sudo().get_param('web.base.url')

        dataUrl = {'reference': reference, 'amount': values['amount']}
        params = urllib.parse.urlencode(dataUrl)
        urlSuccess = urllib.parse.urljoin(base_url, "/payment/qpay/return")
        urlFinalSuccess = "{0}?{1}".format(urlSuccess, params)
        # / Datos de la URL

        # Modeda
        currency_name = ""
        if values['currency'].name == 'GTQ':
            currency_name = 'GTQ'
        else:
            currency_name = 'USD'
        # / Moneda
        url_orgin = self._get_qpay_urls()['url_orgin']
        qpay_tx_values = dict(values)
        qpay_tx_values.update({
            'qpay_login': acquirer.qpay_login,
            'qpay_key_id': acquirer.qpay_key_id,
            'qpay_key_text': acquirer.qpay_key_text,
            'qpay_amount': values['amount'],
            'qpay_reference': reference,
            'qpay_return': '%s' % urllib.parse.urljoin(base_url, QPAYController._return_url),
            'qpay_products': products_detail,
            'qpay_url_success': '',
            'qpay_url_error': urllib.parse.urljoin(base_url, "/shop/cart"),
            'qpay_url_cancel': urllib.parse.urljoin(base_url, "/shop/cart"),
            'qpay_url_relay': urlFinalSuccess,
            'qpay_url_origin': url_orgin,
            'qpay_currency_code': currency_name
        })

        token = self._set_redirect_url(qpay_tx_values)
        if token:
            token = json.loads(token)
        qpay_tx_values.update({
            'qpay_token': token["data"]["token"],
            'qpay_web_pay_url': self._get_qpay_urls()['web_pay_url']
        })

        return qpay_tx_values

    def qpay_get_form_action_url(self):
        print("qpay_get_form_action_url")
        # logging.warning("Entra a la función qpay_get_form_action_url")
        # logging.warning(self._get_qpay_urls()['web_url'])
        # self.ensure_one()
        return '/payment/qpay/process/'
        # return self._get_qpay_urls()['web_pay_url']


class TxQpay(models.Model):
    _inherit = 'payment.transaction'

    qpay_txnid = fields.Char('Transaction ID')

    @api.model
    def _qpay_form_get_tx_from_data(self, data):
        print("_qpay_form_get_tx_from_data")

        """ Given a data dict coming from QPAY, verify it and find the related
        transaction record. """
        origin_data = dict(data)
        reference = data.get('reference')
        # logging.warning(reference)
        # logging.warning(origin_data)
        order = reference
        if not reference:
            error_msg = _('QPAY: received data with missing reference (%s)') % (reference)
            # _logger.info(error_msg)
            raise ValidationError(error_msg)

        # order = reference.split('--')[0]
        if reference:
            tx_ids = self.search([('reference', '=', reference.replace('+', ' '))])
            # logging.warning(tx_ids)
            if not tx_ids or len(tx_ids) > 1:
                error_msg = 'QPAY: received data for reference %s' % (order)
                if not tx_ids:
                    error_msg += '; no order found'
                else:
                    error_msg += '; multiple order found'
                # _logger.info(error_msg)
                raise ValidationError(error_msg)
            # tx = self.env['payment.transaction'].browse(tx_ids[0])
            # print("11111tax_ids",tx_ids)
            return tx_ids

    def _qpay_form_get_invalid_parameters(self, data):
        print("_qpay_form_get_invalid_parameters")
        invalid_parameters = []
        if float_compare(float(data.get('amount', '0.0')), self.amount, 2) != 0:
            invalid_parameters.append(('amount', data.get('amount'), '%.2f' % self.amount))
        if self.acquirer_reference and data.get('reference') != self.acquirer_reference:
            invalid_parameters.append(
                ('Transaction Id', data.get('reference'), self.acquirer_reference))
        # print("111111",invalid_parameters)
        return invalid_parameters

    def _qpay_form_validate(self, data):
        print("_qpay_form_validate!!",data)

        status_code = data.get('response', '3')
        x_response_code = data.get('x_response_code')
        if x_response_code == '1':
            self.write({
                'acquirer_reference': data.get('reference'),
                'qpay_txnid': data.get('x_trans_id'),
                'date': fields.Datetime.now(),
            })
            self._set_transaction_done()
            return True
            # return werkzeug.utils.redirect("/shop/confirmation")
        else:
            error = 'QPAY: feedQPAYk error'
            # _logger.info(error)
            self.write({
                'state': 'error',
                'state_message': error,
                'qpay_txnid': data.get('x_trans_id'),
            })
            self._set_transaction_pending()
            return False
