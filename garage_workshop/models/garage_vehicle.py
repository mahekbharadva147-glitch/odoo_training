from odoo import models, fields, _


class GarageVehicle(models.Model):
    _name = 'garage.vehicle'
    _description = 'Garage Vehicle'

    brand = fields.Char()
    vehicle_id = fields.Char()
    active = fields.Boolean()
    last_repair_date = fields.Datetime(readonly=True)
    model_name = fields.Char()
    owner_id = fields.Integer(required=True)

    
    owner_id = fields.Many2one('res.partner')


    def action_vehicle_related(self):
        return {
            "type": "ir.actions.act_window",
            "res_model": "garage.workshop",
            "name": _("Garage Workshop"),
            'view_mode': 'list,form',
        }
