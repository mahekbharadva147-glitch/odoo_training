from odoo import api, fields, models, _, Command

class ServiceTypes(models.Model):
    _name = "service.types"
    _description = "Service Types"

    name = fields.Char(required=True)
    color = fields.Integer()
    active = fields.Boolean()
