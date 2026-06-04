from odoo import api, fields, models, _, Command


class LibraryManagement(models.Model):
    _name = "library.managment"
    _description = "Library Management"
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char()
    date = fields.Date()
