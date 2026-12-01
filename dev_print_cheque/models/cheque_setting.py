# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import UserError, ValidationError


class cheque_setting(models.Model):
    _name = 'cheque.setting'
    _description = 'Cheque Setting'

    name = fields.Char('Name', required="1")
    font_size = fields.Float('Font Size', default="14", required="1")
    color = fields.Char('Color', default="#000", required="1")
    set_default = fields.Boolean('Default Template', copy=False)
    company_id = fields.Many2one('res.company',string='Company', default=lambda self:self.env.user.company_id.id, required="1")

    is_partner = fields.Boolean('Print Partner', default=True)
    is_partner_bold = fields.Boolean('Font Bold')
    partner_text = fields.Selection([('prefix', 'Prefix'), ('suffix', 'Suffix')], string='Partner Title')
    partner_m_top = fields.Float('Partner From Top', default=35)
    partner_m_left = fields.Float('Partner From Left', default=35)

    print_partner_address = fields.Boolean('Print Customer Address', default="False")
    partner_address_top_margin = fields.Float('Address From Top')
    partner_address_left_margin = fields.Float('Address From Left')

    is_date = fields.Boolean('Print Date', default=True)
    is_location = fields.Boolean('Print Issue Location', default=True)
    date_formate = fields.Selection([('dd_mm', 'DD MM'), ('mm_dd', 'MM DD')], string='Date Formate', default='dd_mm')
    year_formate = fields.Selection([('yy', 'YY'), ('yyyy', 'YYYY')], string='Year Format', default='yy')
    location_m_top = fields.Float('Location From Top', default=25)
    location_m_left = fields.Float('Location From Left', default=30)
    date_m_top = fields.Float('Date From Top', default=25)
    f_d_m_left = fields.Float('First Digit', default=55)
    s_d_m_left = fields.Float('Second Digit', default=58)
    t_d_m_left = fields.Float('Third Digit', default=68)
    fo_d_m_left = fields.Float('Fourth Digit', default=71)
    fi_d_m_left = fields.Float('Fifth Digit', default=81)
    si_d_m_left = fields.Float('Six Digit', default=84)
    se_d_m_left = fields.Float('Seven Digit', default=87)
    e_d_m_left = fields.Float('Eight Digit', default=90)
    
    date_seprator = fields.Char('Seperator')

    is_amount = fields.Boolean('Print Amount', default=True)
    amt_m_top = fields.Float('Amt From Top', default=24)
    amt_m_left = fields.Float('Amt From Left', default=160)
    is_star = fields.Boolean('Print Star', help="if true then print 3 star before and after Amount", default=True)

    is_currency = fields.Boolean('Print Currency')

    is_amount_word = fields.Boolean('Print Amount Words', default=True)
    is_word_bold = fields.Boolean('Word Font Bold')
    word_in_f_line = fields.Float('Split Words After', default=10,
                                  help="How Many Words You want to print in first line, The rest will go in second line")
    amt_w_m_top = fields.Float('From First Top', default=41)
    amt_w_m_left = fields.Float('From First Left', default=25)
    is_star_word = fields.Boolean('Word Print Star', help="if true then print 3 star before and after Words Amount",
                                  default=True)

    amt_w_s_m_top = fields.Float('From Sec Top', default=46)
    amt_w_s_m_left = fields.Float('From Sec Left', default=25)

    is_company = fields.Boolean('Print Company', default="False")
    c_margin_top = fields.Float('Company From Top', default=80)
    c_margin_left = fields.Float('Company From Left', default=5)

    print_journal = fields.Boolean('Print Journal', default="True")
    journal_margin_top = fields.Float('Journal From Top', default=90)
    journal_margin_left = fields.Float('Journal From Left', default=20)

    is_stub = fields.Boolean('Print Stub')
    stub_margin_top = fields.Float('Stub From Top', default=150)
    stub_margin_left = fields.Float('Stub From Left', default=10)

    is_cheque_no = fields.Boolean('Print Cheque No')
    cheque_margin_top = fields.Float('Cheque From Top', default=80)
    cheque_margin_left = fields.Float('Cheque From Left', default=160)


    is_acc_pay = fields.Boolean('Print A/C PAY', default=True)
    acc_pay_m_top = fields.Float('Pay From Top', default=50)
    acc_pay_m_left = fields.Float('Pay From Left', default=40)
    
    is_f_line_sig = fields.Boolean('Print Signature')
    f_sig_m_top = fields.Float('Sign From Top', default=200)
    f_sig_m_left = fields.Float('Sign From Left', default=300)
    
    is_s_line_sig = fields.Boolean('Second Print Signature')
    s_sig_m_top = fields.Float('From Top', default=200)
    s_sig_m_left = fields.Float('From Left', default=90)
    
    is_print_footer_text = fields.Boolean('Print Footer Text')
    is_footer_text_bold = fields.Boolean('Footer Font Bold')
    cheque_footer_text = fields.Char('Footer Text')
    footer_font_size = fields.Integer('Footer Font Size', default=13)
    footer_m_top = fields.Float('Footer From Top', default=240)
    footer_m_left = fields.Float('Footer From Left', default=240)
    
    
    @api.constrains('set_default', 'company_id')
    def _check_description(self):
        for line in self:
            if line.set_default:
                line_ids = self.env['cheque.setting'].search([('set_default','=',True),('company_id','=',line.company_id.id)])
                if len(line_ids) > 1:
                    raise ValidationError("One Company have one default cheque template")





# vim:expandtab:smartindent:tabstop=4:4softtabstop=4:shiftwidth=4:
