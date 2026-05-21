from odoo import models, fields, _


class Book(models.Model):
    _name = 'book'
    _description = 'Book'

    name = fields.Char(default="mahi")
    date = fields.Date(string="Incoming Date")
    serial = fields.Integer()
    text = fields.Text(default="mahi")
    author_email  = fields.Char()
    state = fields.Selection(
        selection=[
            ('available', 'Available'),
            ('unavailable', 'Unavailable'),
        ],
        string="State",
        default="unavailable"
    )
    library_count = fields.Integer()

    def action_unavailable(self):
        self.write({'state': 'unavailable'})

    def action_open_related_taxes(self):
        return {
            "type": "ir.actions.act_window",
            "res_model": "library.managment",
            "name": _("Library Management"),
            'view_mode': 'list,form',
        }

    