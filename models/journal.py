from odoo import models, fields

class Journal(models.Model):
    _name = 'journal'

    name = fields.Char(string="Reference")
    date = fields.Date(default=fields.Date.today)

    line_ids = fields.One2many(
        'journal.line',
        'journal_id',
        string="Journal Lines"
    )


class HospitalJournalLine(models.Model):
    _name = 'journal.line'

    journal_id = fields.Many2one('journal')
    account_id = fields.Many2one('account')
    debit = fields.Float()
    credit = fields.Float()