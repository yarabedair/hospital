from odoo import models, fields, api, exceptions, _
from datetime import date, datetime, timedelta
from odoo.exceptions import UserError, ValidationError

class Registration(models.Model):
    _name = 'hospital.registration'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Patient Registration'

    patient_id = fields.Many2one('patients', string='Patient', required=True)
    doctor_id = fields.Many2one('doctors', string='Doctor')
    service_table = fields.One2many('doctor.services.model', 'reg_id', string='Service Table', required=True)
    date = fields.Date(string='Date', default=fields.Date.today)
    state = fields.Selection([
        ('On The Fly', 'On The Fly'), ('Arrived', 'Arrived'),
        ('Cancelled', 'Cancelled'),
        ('done', 'Done')],
        string="State", default="On The Fly")
    current_date = fields.Date(default=fields.Date.today(), string="current", readonly=True)
    age = fields.Integer(string='Age', related='patient_id.age', readonly=False)
    dob = fields.Date(string='Date Of Birth', related='patient_id.dob', readonly=False)
    nat_id = fields.Char(string='National ID', related='patient_id.nat_id', readonly=False)
    gender = fields.Selection([('Male', 'Male'), ('Female', 'Female')], string='Gender', default='Male',
                              related='patient_id.gender', readonly=False)
    phone = fields.Char(string='Phone Number', related='patient_id.phone', readonly=False)
    address = fields.Char(string='Address', related='patient_id.address', readonly=False)
    email = fields.Char(string='Email', related='patient_id.email', readonly=False)
    is_foreign = fields.Boolean(string="Is Foreign", related='patient_id.is_foreign', readonly=False)
    passport_number = fields.Char(string='Passport Number', related='patient_id.passport_number', readonly=False)

    def confirm(self):
        for rec in self:
            self.state = 'done'

    def cancel(self):
        for rec in self:
            rec.state = 'Cancelled'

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

    @api.model
    def create(self, vals):
        record = super().create(vals)
        record.state = 'Arrived'
        return record
