from odoo import models, fields, _


class BookType(models.Model):
    _name = 'book.type'
    _description = 'Book Type'

    name = fields.Char(required=True)
    date = fields.Date(string="Incoming Date")
    serial = fields.Integer()
    text = fields.Text(default="mahi")
    author_email  = fields.Char()
    state = fields.Selection(
        selection=[
            ('draft', 'Draft'),
            ('publish', 'Publish'),
        ],
        string="State",
        default="draft"
    )
    library_count = fields.Integer()

    def action_publish(self):
        self.write({'state': 'publish'})

    def action_open_related_taxes(self):
        return {
            "type": "ir.actions.act_window",
            "res_model": "library.managment",
            "name": _("Library Management"),
            'view_mode': 'list,form',
            'context' {
                'default_field_name': 'value',
            }
        }

    