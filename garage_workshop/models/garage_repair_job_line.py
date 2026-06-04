from odoo import models, fields

class GarageRepairJobLine(models.Model):
    _name = 'garage.repair.job.line'
    _description = 'Garage Repair Job Line'

    name = fields.Char()
    date = fields.Date()
    job_id = fields.Integer()
    description = fields.Char()
    quantity = fields.Float()
    product_id = fields.Many2one('product.product')
    is_done = fields.Boolean()
    
    repair_job_id = fields.Many2one('garage.repair.job')
