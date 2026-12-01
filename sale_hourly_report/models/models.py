# -*- coding: utf-8 -*-
import pytz

from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = "sale.order"

    order_date = fields.Date("Order Date", compute="compute_order_date_time", store=True)
    order_in_hour = fields.Selection([('0', '00:00 - 00:59 hrs'),
                                      ('1', '01:00 - 01:59 hrs'),
                                      ('2', '02:00 - 02:59 hrs'),
                                      ('3', '03:00 - 03:59 hrs'),
                                      ('4', '04:00 - 04:59 hrs'),
                                      ('5', '05:00 - 05:59 hrs'),
                                      ('6', '06:00 - 06:59 hrs'),
                                      ('7', '07:00 - 07:59 hrs'),
                                      ('8', '08:00 - 08:59 hrs'),
                                      ('9', '09:00 - 09:59 hrs'),
                                      ('10', '10:00 - 10:59 hrs'),
                                      ('11', '11:00 - 11:59 hrs'),
                                      ('12', '12:00 - 12:59 hrs'),
                                      ('13', '13:00 - 13:59 hrs'),
                                      ('14', '14:00 - 14:59 hrs'),
                                      ('15', '15:00 - 15:59 hrs'),
                                      ('16', '16:00 - 16:59 hrs'),
                                      ('17', '17:00 - 17:59 hrs'),
                                      ('18', '18:00 - 18:59 hrs'),
                                      ('19', '19:00 - 19:59 hrs'),
                                      ('20', '20:00 - 20:59 hrs'),
                                      ('21', '21:00 - 21:59 hrs'),
                                      ('22', '22:00 - 22:59 hrs'),
                                      ('23', '23:00 - 23:59 hrs')
                                      ])

    @api.depends('date_order')
    def compute_order_date_time(self):
        for rec in self:
            date_time = rec.date_order
            if date_time:
                rec.order_date = date_time.date()
                timezone = self._context.get('tz') or self.env.user.partner_id.tz or 'AMERICA/GUATEMALA'
                # user_time_zone = pytz.timezone(self.env.user.partner_id.tz)
                user_time_zone = pytz.timezone(timezone)
                user_time = pytz.utc.localize(date_time, is_dst=False)
                now_local_datetime = user_time.astimezone(user_time_zone)
                time = now_local_datetime.time()
                time_in_float = time.hour
                rec.order_in_hour = str(time_in_float)
            else:
                rec.order_date = False
                rec.order_in_hour = False


class SaleReport(models.Model):
    _inherit = "sale.report"
    _order = 'date desc, order_in_hour desc'

    order_in_hour = fields.Selection([('0', '00:00 - 00:59 hrs'),
                                      ('1', '01:00 - 01:59 hrs'),
                                      ('2', '02:00 - 02:59 hrs'),
                                      ('3', '03:00 - 03:59 hrs'),
                                      ('4', '04:00 - 04:59 hrs'),
                                      ('5', '05:00 - 05:59 hrs'),
                                      ('6', '06:00 - 06:59 hrs'),
                                      ('7', '07:00 - 07:59 hrs'),
                                      ('8', '08:00 - 08:59 hrs'),
                                      ('9', '09:00 - 09:59 hrs'),
                                      ('10', '10:00 - 10:59 hrs'),
                                      ('11', '11:00 - 11:59 hrs'),
                                      ('12', '12:00 - 12:59 hrs'),
                                      ('13', '13:00 - 13:59 hrs'),
                                      ('14', '14:00 - 14:59 hrs'),
                                      ('15', '15:00 - 15:59 hrs'),
                                      ('16', '16:00 - 16:59 hrs'),
                                      ('17', '17:00 - 17:59 hrs'),
                                      ('18', '18:00 - 18:59 hrs'),
                                      ('19', '19:00 - 19:59 hrs'),
                                      ('20', '20:00 - 20:59 hrs'),
                                      ('21', '21:00 - 21:59 hrs'),
                                      ('22', '22:00 - 22:59 hrs'),
                                      ('23', '23:00 - 23:59 hrs')
                                      ])

    def _query(self, with_clause='', fields={}, groupby='', from_clause=''):
        with_ = ("WITH %s" % with_clause) if with_clause else ""

        select_ = """
            min(l.id) as id,
            l.product_id as product_id,
            t.uom_id as product_uom,
            sum(l.product_uom_qty / u.factor * u2.factor) as product_uom_qty,
            sum(l.qty_delivered / u.factor * u2.factor) as qty_delivered,
            sum(l.qty_invoiced / u.factor * u2.factor) as qty_invoiced,
            sum(l.qty_to_invoice / u.factor * u2.factor) as qty_to_invoice,
            sum(l.price_total / CASE COALESCE(s.currency_rate, 0) WHEN 0 THEN 1.0 ELSE s.currency_rate END) as price_total,
            sum(l.price_subtotal / CASE COALESCE(s.currency_rate, 0) WHEN 0 THEN 1.0 ELSE s.currency_rate END) as price_subtotal,
            sum(l.untaxed_amount_to_invoice / CASE COALESCE(s.currency_rate, 0) WHEN 0 THEN 1.0 ELSE s.currency_rate END) as untaxed_amount_to_invoice,
            sum(l.untaxed_amount_invoiced / CASE COALESCE(s.currency_rate, 0) WHEN 0 THEN 1.0 ELSE s.currency_rate END) as untaxed_amount_invoiced,
            count(*) as nbr,
            s.name as name,
            s.date_order as date,
            s.order_in_hour AS order_in_hour,
            s.state as state,
            s.partner_id as partner_id,
            s.user_id as user_id,
            s.company_id as company_id,
            s.campaign_id as campaign_id,
            s.medium_id as medium_id,
            s.source_id as source_id,
            extract(epoch from avg(date_trunc('day',s.date_order)-date_trunc('day',s.create_date)))/(24*60*60)::decimal(16,2) as delay,
            t.categ_id as categ_id,
            s.pricelist_id as pricelist_id,
            s.analytic_account_id as analytic_account_id,
            s.team_id as team_id,
            p.product_tmpl_id,
            partner.country_id as country_id,
            partner.industry_id as industry_id,
            partner.commercial_partner_id as commercial_partner_id,
            sum(p.weight * l.product_uom_qty / u.factor * u2.factor) as weight,
            sum(p.volume * l.product_uom_qty / u.factor * u2.factor) as volume,
            l.discount as discount,
            sum((l.price_unit * l.product_uom_qty * l.discount / 100.0 / CASE COALESCE(s.currency_rate, 0) WHEN 0 THEN 1.0 ELSE s.currency_rate END)) as discount_amount,
            s.id as order_id
        """

        for field in fields.values():
            select_ += field

        from_ = """
                sale_order_line l
                      join sale_order s on (l.order_id=s.id)
                      join res_partner partner on s.partner_id = partner.id
                        left join product_product p on (l.product_id=p.id)
                            left join product_template t on (p.product_tmpl_id=t.id)
                    left join uom_uom u on (u.id=l.product_uom)
                    left join uom_uom u2 on (u2.id=t.uom_id)
                    left join product_pricelist pp on (s.pricelist_id = pp.id)
                %s
        """ % from_clause

        groupby_ = """
            l.product_id,
            l.order_id,
            t.uom_id,
            t.categ_id,
            s.name,
            s.date_order,
            s.order_in_hour,
            s.partner_id,
            s.user_id,
            s.state,
            s.company_id,
            s.campaign_id,
            s.medium_id,
            s.source_id,
            s.pricelist_id,
            s.analytic_account_id,
            s.team_id,
            p.product_tmpl_id,
            partner.country_id,
            partner.industry_id,
            partner.commercial_partner_id,
            l.discount,
            s.id %s
        """ % (groupby)

        return '%s (SELECT %s FROM %s WHERE l.product_id IS NOT NULL GROUP BY %s)' % (with_, select_, from_, groupby_)
