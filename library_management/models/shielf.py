from odoo import models, fields, _


class Shielf(models.Model):
    _name = 'shielf'
    _description = 'Shielf'

    name = fields.Char(default="mahi")
    date = fields.Date(string="Incoming Date")
    serial = fields.Integer()
    text = fields.Text(default="mahi")
    author_email  = fields.Char()
    state = fields.Selection(
        selection=[
            ('active', 'Active'),
            ('inactive', 'Inactive'),
        ],
        string="State",
        default="active"
    )
    library_count = fields.Integer()

    def action_inactive(self):
        self.write({'state': 'inactive'})

    def action_open_related_taxes(self):
        return {
            "type": "ir.actions.act_window",
            "res_model": "library.managment",
            "name": _("Library Management"),
            'view_mode': 'list,form',
        }

    