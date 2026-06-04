from odoo import models, fields


class BookData(models.Model):
    _name = 'booking.data'
    _description = 'Booking Data'

    customer_id = fields.Many2one('res.partner')
    fee = fields.Integer()
    age = fields.Integer()
    book_no = fields.Integer()
    customer_email  = fields.Char()
    book_ids = fields.One2many('book', 'booking_date_id')
    

    