
from odoo import models, fields , api

class Account(models.Model):
    _name = 'account'
    _description = 'Hospital Account'

    code = fields.Char(string="Code", required=True)
    name = fields.Char(string="Account Name", required=True)
    account_type = fields.Selection([
        ('asset', 'Asset'),
        ('liability', 'Liability'),
        ('income', 'Income'),
        ('expense', 'Expense'),
    ], required=True)

    balance = fields.Float(string="Balance", readonly=True)