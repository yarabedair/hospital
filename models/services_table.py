from odoo import models, fields, api, exceptions, _
from odoo.exceptions import UserError, ValidationError
from datetime import datetime, timedelta, timezone
import json


class DoctorServices(models.Model):
    _name = 'doctor.services.model'
    _rec_name = 'service_id'

    service_id = fields.Many2one('product.template', string='Service')
    service_id_domain = fields.Char(string='Service Domain', compute='domain_service_id')
    service_cost = fields.Float(string='Price', related='service_id.list_price')
    product_category = fields.Many2one('product.category', string='Category')
    qty = fields.Integer('Quantity', default=1)
    reg_id = fields.Many2one('hospital.registration')
    account_id = fields.Many2one('accounting')

    # @api.depends('service_id', 'product_category')
    @api.onchange('service_id', 'product_category')
    def domain_service_id(self):
        service_ids = self.env['product.template'].search([('categ_id', '=', self.product_category.id)])
        if service_ids:
            self.service_id_domain = json.dumps([('id', 'in', service_ids.ids)])
        else:
            self.service_id_domain = json.dumps([('id', 'in', [])])
