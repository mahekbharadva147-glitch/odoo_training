from odoo import api, fields, models,_

class GarageRepairJob(models.Model):
	_name = 'garage.repair.job'
	_description = 'Garage Repair Job'

	partner_id = fields.Many2one('res.partner', compute="_compute_partner_id", store=True)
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
	line_ids = fields.One2many('garage.repair.job.line','repair_job_id')
	notes = fields.Html()
	cancel_reason = fields.Text()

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

	customer_ids = fields.Many2many('res.partner')
	customer_count = fields.Integer(compute="compute_customer_count")                                                                          


	def compute_customer_count(self):
		for rec in self:
			rec.customer_count = 0
			if rec.customer_ids:
				rec.customer_count = len(rec.customer_ids)
				rec.notes = "sdsdsd"


	@api.onchange('vehicle_id')
	def _onchange_vehicle_id(self):
	    self.partner_id = False
	    if self.vehicle_id.owner_id:
	        self.partner_id = self.vehicle_id.owner_id.id

	@api.depends('vehicle_id', 'vehicle_id.owner_id')
	def _compute_partner_id(self):
		for record in self:
			record.partner_id = False
			if record.vehicle_id.owner_id:
				record.partner_id = record.vehicle_id.owner_id.id

	def action_confirmed(self):
		self.write({'state': 'confirmed'})

	def action_cancel(self):
		self.write({'state': 'cancel'})

	def action_draft(self):
		 self.write({'state': 'draft'})

	def action_in_progress(self):
		 self.write({'state': 'in_progress'})

	def action_ready(self):
		 self.write({'state': 'ready'})

	def action_done(self):
		 self.write({'state': 'done'})

	def action_show_customer(self):
		return {
			"type": "ir.actions.act_window",
			"res_model": "res.partner",
			"name": _("Garage Workshop"),
			'domain': [('id', 'in', self.partner_id.id)],
			'view_mode': 'list,form',
		}

	def action_vehicle_related(self):
		return {
			"type": "ir.actions.act_window",
			"res_model": "garage.workshop",
			"name": _("Garage Workshop"),
			'view_mode': 'list,form',
		}