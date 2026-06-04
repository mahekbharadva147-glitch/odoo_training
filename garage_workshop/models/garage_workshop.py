from odoo import api, fields, models, _, Command

class GarageWorkshop(models.Model):
    _name = "garage.workshop"
    _description = "Garage Workshop"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    
    name = fields.Char()
    date = fields.Date()
    partner_id = fields.Many2one('res.partner')
    vehicle_id = fields.Many2one( 'garage.vehicle')
    mechanic_id = fields.Many2one('garage.mechanic')
    service_types_id = fields.Many2one( 'service.types')
    expected_date = fields.Date(string='Expected Date')
    complaint = fields.Text(string='Complaint')
    line_count = fields.Integer(readonly=True)
    lines_pending_count = fields.Integer(readonly=True)
    priority = fields.Selection(
        [
            ('normal', 'Normal'),
            ('urgent', 'Urgent'),
        ],
    )
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('cancel', 'Cancel'),
            ('confirmed', 'Confirmed'),
            ('in_progress', 'In Progress'),
            ('ready', 'Ready'),
            ('done', 'Done'),
        ],
        string='State',
        default='cancel'
    ) 
    image = fields.Image()  

    