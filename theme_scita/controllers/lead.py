from odoo import http
from odoo.http import request

class WebsiteContactController(http.Controller):

    @http.route('/create_lead', type='http', auth="public", website=True)
    def create_lead(self, **post):
        print("hoooola!!")
        # Obtener los datos del formulario
        name = post.get('Your Name')
        phone = post.get('Phone Number')
        email = post.get('email_from')
        subject = post.get('subject')
        question = post.get('Your Question')

        # Crear la lead en el módulo de CRM
        lead_vals = {
            'name': subject,
            'contact_name': name,
            'phone': phone,
            'email_from': email,
            'description': question,
        }

        lead = request.env['crm.lead'].sudo().create(lead_vals)

        # Redirigir a la página de agradecimiento
        return request.redirect('/')
