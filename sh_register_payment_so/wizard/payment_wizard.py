# Part of Softhealer Technologies.

from odoo import models, fields, api, exceptions, _
import odoo.addons.decimal_precision as dp


class AdvancePaymentWizard(models.TransientModel):
    _name = "account.payment.wizard"
    _description = "Payment Wizard"

    """ Defined Fields"""
    sh_origin = fields.Char(string="Origin", readonly=True)
    sh_payment_amount = fields.Float(
        "Advance Pay Amount", digits=dp.get_precision('Product Price'))
    sh_total_amount = fields.Float("Total Amount", readonly=True)
    tipo_pago = fields.Selection(related="sh_journal_id.tipo_pago", string="Tipo Pago")
    sh_total_received = fields.Float("Total Received")
    sh_total_change = fields.Float("Total Change")
    sh_date = fields.Date("Payment Date", required=True,
                          default=fields.Date.context_today)
    sh_currency_rate = fields.Float(
        "Currency Rate", digits=(16, 6), default=1.0, readonly=True)
    sh_currency_id = fields.Many2one(
        "res.currency", string="Payment Currency", readonly=True)

    """ Method to get default journal_id populate"""
    @api.model
    def _default_journal_id(self):
        return self.env['account.journal'].search([], limit=1)

    sh_journal_id = fields.Many2one(
        'account.journal', string="Payment (Journal)", required=True, default=_default_journal_id)

    """ Method to get default payment_id populate"""
    @api.model
    def _default_payment_id(self):
        return self.env['account.payment.method'].search([], limit=1)

    sh_payment_method_id = fields.Many2one(
        'account.payment.method', string="Payment Method", default=_default_payment_id)

    """ Method to validate advance payment amount"""
    @api.constrains('sh_payment_amount')
    def validate_advance_amount(self):
        if self.sh_payment_amount <= 0:
            raise exceptions.ValidationError(_("Amount of advance must be "
                                               "positive."))
        if self.env.context.get('active_id', False):
            order = self.env["sale.order"].\
                browse(self.env.context['active_id'])
            if self.sh_payment_amount > order.sh_amount_resisual:
                raise exceptions.ValidationError(_("Amount of advance is "
                                                   "greater than residual "
                                                   "amount on sale"))

    """ Method to auto populate some of the values in payment wizard """
    @api.model
    def default_get(self, fields):
        rec = super(AdvancePaymentWizard, self).default_get(fields)
        active_id = self._context.get('active_id')
        active_model = self._context.get('active_model')
        sale_order = self.env[active_model].browse(active_id)
        if not rec.get('sh_origin') and (not fields or 'sh_origin' in fields):
            rec['sh_origin'] = sale_order.name
            rec['sh_total_amount'] = sale_order.amount_total
            rec['sh_currency_id'] = sale_order.pricelist_id.currency_id.id
            rec['sh_currency_rate'] = self.env['res.currency']._get_conversion_rate(
                sale_order.company_id.currency_id, sale_order.currency_id, sale_order.company_id, sale_order.date_order)
        return rec

    """ Method to Post payment data to account.payment object """

    def make_advance_payment(self):
        sale_order = self.env[self._context.get('active_model')].browse(
            self._context.get('active_id'))
        partner_id = sale_order.partner_id.id
        date = self[0].sh_date
        company = sale_order.company_id

        """ Preparing payment values to create record in account.payment object """
        payment_values = {'payment_type': 'inbound',
                          'partner_id': partner_id,
                          'partner_type': 'customer',
                          'journal_id': self[0].sh_journal_id.id,
                          'company_id': company.id,
                          'currency_id': sale_order.pricelist_id.currency_id.id,
                          'date': date,
                          'amount': self[0].sh_payment_amount,
                          'sale_id': sale_order.id,
                          'ref': self[0].sh_origin or sale_order.name,
                          'payment_method_id': self.sh_payment_method_id.id
                          }
        payment = self.env['account.payment'].create(payment_values)
        payment.action_post()

    @api.onchange("sh_total_received", "sh_total_amount")
    def _onchannge_vuelto(self):
        if self.sh_total_received > self.sh_payment_amount:
            self.sh_total_change = self.sh_total_received - self.sh_payment_amount
        if self.sh_total_received <= self.sh_payment_amount:
            self.sh_total_change = 0.00
