from odoo import models, fields, _


class Book(models.Model):
    _name = 'book'
    _description = 'Book'

    name = fields.Char()
    date = fields.Date(string="Incoming Date")
    serial = fields.Integer()
    text = fields.Text()
    author_email  = fields.Char()
    state = fields.Selection(
        selection=[
            ('unavailable', 'Unavailable'),
            ('available', 'Available'),
        ],
        string="State",
        default="unavailable"
    )
    library_count = fields.Integer()
    book_type_id = fields.Many2one('book.type')
    booking_date_id = fields.Many2one('booking.data')
    shielf_ids = fields.Many2many('shielf', "ref_shielf_ids")

    def action_unavailable(self):
        self.write({'state': 'unavailable'})

    def action_available(self):
        self.write({'state': 'available'})

    