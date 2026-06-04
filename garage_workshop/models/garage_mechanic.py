from odoo import models, fields,_


class GarageMechanic(models.Model):
    _name = 'garage.mechanic'
    _description = 'Garage Mechanic'

    user_id = fields.Char()
    phone = fields.Integer()
    email = fields.Char()
    active = fields.Boolean()
    
    service_types_ids = fields.Many2many('service.types', 'ref_service_types_rel')
    user_id = fields.Many2one('res.users')
    
    def action_mechanic_related(self):
        return {
            "type": "ir.actions.act_window",
            "res_model": "garage.workshop",
            "name": _("Garage Workshop"),
            'view_mode': 'list,form',
        }
