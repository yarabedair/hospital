from odoo import models, fields, api, exceptions, _
from datetime import date, datetime, timedelta
from odoo.exceptions import UserError, ValidationError
import re


class Patients(models.Model):
    _name = 'patients'
    _description = 'Patients'
    _rec_name = 'nickname'
    _rec_names_search = ['nickname', 'phone']

    nickname = fields.Char(string='Nickname')
    age = fields.Integer(string='Age')
    dob = fields.Date(string='Date Of Birth')
    nat_id = fields.Char(string='National ID')
    gender = fields.Selection([('Male', 'Male'), ('Female', 'Female')], string='Gender')
    phone = fields.Char(string='Phone Number')
    address = fields.Char(string='Address')
    is_foreign = fields.Boolean(string="Is Foreign")
    passport_number = fields.Char(string='passport_number')
    email = fields.Char(string='Email')

    @api.onchange('dob')
    def get_age(self):
        for rec in self:
            if rec.dob:
                rec.age = int(date.today().year - rec.dob.year - (
                        (date.today().month, date.today().day) < (rec.dob.month, rec.dob.day)))

    @api.model
    def create(self, vals):
        partner = self.env['res.partner'].create({
            'name': vals.get('nickname') or 'Unnamed Patient'})
        vals['partner_id'] = partner.id
        patient = super().create(vals)
        return patient

    @api.constrains('phone')
    def _check_phone_number(self):
        for record in self:
            if record.phone:
                clean_phone = re.sub(r'\D', '', record.phone)
                if len(clean_phone) != 11 or not clean_phone.startswith('01'):
                    raise ValidationError(_("Phone number must be 11 digits and start with '01'"))

    @api.onchange('phone')
    def _onchange_phone(self):
        if self.phone:
            phone_number = re.sub(r'[^\d]', '', self.phone)
            self.phone = phone_number

    @api.onchange('nat_id')
    @api.depends('nat_id')
    def compute_national_id(self):
        year_indication = 0
        month = 0
        year = 0
        day = 0
        for rec in self:
            if rec.nat_id:
                if (len(rec.nat_id) != 14) or (int(rec.nat_id[0]) not in [2, 3]):
                    raise exceptions.ValidationError('National ID not validate')
                else:
                    if rec.nat_id[0] == '2':
                        year_indication = 1900
                    elif rec.nat_id[0] == '3':
                        year_indication = 2000

                    year = int(year_indication) + int(rec.nat_id[1:3])
                    month = rec.nat_id[3:5]
                    day = rec.nat_id[5:7]
                    full_birth_date = str(year) + '/' + month + '/' + day
                    dob = datetime.strptime(full_birth_date, '%Y/%m/%d')
                    rec.dob = dob.date()
                rec.age = (datetime.today() - dob).days / 365
                if int(rec.nat_id[12]) % 2 == 0:
                    rec.gender = 'Female'
                else:
                    rec.gender = 'Male'
