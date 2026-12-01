# -*- coding: utf-8 -*-

from odoo import models,fields, api
from odoo import tools



class account_voucher(models.Model):
    _inherit ='account.payment'
    
    @api.model
    def _get_check_formate(self):
        company_id = self.env.user.company_id.id
        formate_id = self.env['cheque.setting'].search([('set_default','=',True),('company_id','=',company_id)],limit=1)
        return formate_id.id



    cheque_formate_id = fields.Many2one('cheque.setting', 'Cheque Formate', default=_get_check_formate)
    cheque_no = fields.Char('Cheque No')
    issue_location = fields.Char(string="Lugar de Emision", default="Guatemala, ")

    #text_free = fields.Char('Free Text')
    #partner_text = fields.Char('Partner Title')


    
# vim:expandtab:smartindent:tabstop=4:4softtabstop=4:shiftwidth=4:    
