from odoo import models, fields


class BookDate(models.Model):
    _name = 'book.date'
    _description = 'Book Date'

    book_name = fields.Char()
    fee = fields.Integer()
    age = fields.Integer()
    book_no = fields.Integer()
    author_email  = fields.Char()
    

    