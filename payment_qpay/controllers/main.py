# -*- coding: utf-8 -*-

import logging
import pprint
import werkzeug
import requests
import json

from odoo import http, SUPERUSER_ID
from odoo.http import request


_logger = logging.getLogger(__name__)


class QPAYController(http.Controller):
    _return_url = '/payment/qpay/return'

    @http.route([
        '/payment/qpay/return',
    ], type='http', auth='none')
    def qpay_return(self, **post):
        print("qpay_return!!!!!",post)
        """ QpayPro """
        #values = dict(self._context.get('params', {}))
        #logging.warning(post)
        #_logger.info('Qpay: entering form_feedback with post data %s', pprint.pformat(post))  # debug
        request.env['payment.transaction'].sudo().form_feedback(post, 'qpay')
        #_logger.warning(post)
        #raise UserError(post.text)   
        #print("qpay_return>>>>>>Post>>>",post)     
        return werkzeug.utils.redirect('/payment/process')

    @http.route([
        '/payment/qpay/process/',
    ], type='http', auth='public', csrf=False)
    def qpay_process(self, **post):
        logging.warning("qpay_process>>>>>>>qpay_process")
        logging.warning(post)

        print("sdfsdssss")
        
        url = "{0}?token={1}".format(post['x_url_web_pay'],post['x_token'])
        if post['x_token'] == 'token':
            url = 'http://localhost:8081/'
        return werkzeug.utils.redirect(url)



