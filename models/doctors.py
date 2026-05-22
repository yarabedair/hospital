from odoo import models, fields, api, exceptions, _
from datetime import date


class Doctors(models.Model):
    _name = 'doctors'
    _rec_name = 'name'

    name = fields.Char(string='Name')
    age = fields.Integer(string='Age')
    dob = fields.Date(string='Date OF Birth')
    phone = fields.Char(string='Phone Number')
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')], string='Gender', default='male', readonly=False)

    @api.onchange('dob')
    def get_age(self):
        for rec in self:
            if rec.dob:
                rec.age = int(date.today().year - rec.dob.year - (
                        (date.today().month, date.today().day) < (rec.dob.month, rec.dob.day)))
