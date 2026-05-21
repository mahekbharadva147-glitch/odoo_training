from odoo import api, fields, models, _, Command


class LibraryManagement(models.Model):
    _name = "library.managment"
    _description = "Library Management"

    name = fields.Char()
    date = fields.Date()
