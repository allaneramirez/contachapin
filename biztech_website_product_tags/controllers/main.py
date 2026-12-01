# -*- coding: utf-8 -*-
# Part of AppJetty. See LICENSE file for full copyright and licensing details.

import re
from odoo import http, _
from odoo.http import request
from odoo.addons.http_routing.models.ir_http import slug
from odoo.addons.website_sale.controllers.main import WebsiteSale
from odoo.addons.website_sale.controllers.main import TableCompute


class WebsiteSale(WebsiteSale):

    @http.route()
    def shop(self, page=0, category=None, search='', ppg=False, **post):
        ppg = request.env['website'].get_current_website().shop_ppg
        result = super(WebsiteSale, self).shop(page=page,
                                               category=category,
                                               search=search,
                                               ppg=ppg,
                                               **post)

        cat_id = []
        attrib_list = request.httprequest.args.getlist('attrib')
        attrib_values = [list(map(int, v.split("-"))) for v in attrib_list if v]
        attributes_ids = set([v[0] for v in attrib_values])
        attrib_set = set([v[1] for v in attrib_values])
        domain = request.website.sale_product_domain()
        domain += self._get_search_domain(search, category, attrib_values)
        url = "/shop"
        # For Product tags
        if post.get('tag'):
            request.session['tag'] = post.get('tag')

        prevurl = request.httprequest.referrer
        if prevurl:
            if not re.search('/shop', prevurl, re.IGNORECASE):
                request.session['tag'] = ""

        # for category filter
        if category != None:
            url = "/shop/category/%s" % slug(category)
            for ids in category:
                cat_id.append(ids.id)
            domain += ['|', ('public_categ_ids.id', 'in', cat_id),
                       ('public_categ_ids.parent_id', 'in', cat_id)]
        # for tag filter
        if request.session.get('tag'):
            session_tag = request.session.get('tag')
            if isinstance(session_tag, list):
                tag = session_tag[0]
            else:
                tag = session_tag
            if tag:
                tag = request.env['biztech.product.tags'].browse(int(tag))
                domain += [('tag_ids', '=', int(tag))]
                request.session["tag"] = [tag.id, tag.name]

        product_obj = request.env['product.template']
        product_count = product_obj.search_count(domain)
        pager = request.website.pager(
            url=url, total=product_count, page=page, step=ppg, scope=7, url_args=post)
        products = product_obj.search(
            domain, limit=ppg, offset=pager['offset'], order=self._get_search_order(post))

        result.qcontext.update({'product_count': product_count})
        result.qcontext.update({'products': products})
        result.qcontext.update({'pager': pager})

        result.qcontext.update({'bins': TableCompute().process(products)})

        return result

    @http.route(['/website_product_tags/removeattribute'],
                type='json', auth='public', website=True)
    def remove_selected_attribute(self, **post):
        if post.get("attr_remove"):
            remove = post.get("attr_remove")
            if remove == "tag":
                request.session[remove] = ''
                return True
