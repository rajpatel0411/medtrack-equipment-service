from odoo import models, fields, api
from odoo.exceptions import ValidationError
class ServiceRequest(models.Model):
    _name = 'medtrack.service.request'
    _description = 'Equipment Service Request'
    _order = 'request_date desc'
   
    name = fields.Char(
    string='Service Request Reference',
    required=True,
)
    equipment_id = fields.Many2one(
        'medtrack.equipment',
        string= 'Equipment',
        required=True,
    )
    
    customer_id = fields.Many2one(
    'medtrack.customer',
    string='Customer',
    related='equipment_id.customer_id',
    store=True,
    readonly=True,
)
    
    request_date = fields.Date(
            string='Request Date',
            required=True,
            default=fields.Date.today,
        )
    
    issue_description = fields.Text(
        string='Issue Description',
        required=True,
    )
   
    diagnosis = fields.Text(
    string='Diagnosis',
    )

    repair_notes = fields.Text(
        string='Repair Notes',
    )

    resolution = fields.Text(
        string='Resolution',
    )
    
    priority = fields.Selection([
    ('low', 'Low'),
    ('normal', 'Normal'),
    ('high', 'High'),
    ('urgent', 'Urgent'),
    ], string='Priority', required=True, default='normal')
    
    technician_id = fields.Many2one(
    'res.users',
    string='Assigned Technician',
    )
    
    state = fields.Selection([
    ('new', 'New'),
    ('assigned', 'Assigned'),
    ('in_progress', 'In Progress'),
    ('resolved', 'Resolved'),
    ('cancelled', 'Cancelled'),
    ], string='Status', required=True, default='new')
    
    @api.constrains('state', 'resolution')
    def _check_resolution(self):
        for record in self:
            if record.state == 'resolved' and not record.resolution:
                raise ValidationError(
                    "A resolution note is required before closing a service request."
                )
    def write(self, vals):
       # print("MEDTRACK WRITE OVERRIDE IS RUNNING", vals)

        allowed_transitions = {
            'new': ['assigned', 'cancelled'],
            'assigned': ['in_progress', 'cancelled'],
            'in_progress': ['resolved', 'cancelled'],
            'resolved': [],
            'cancelled': [],
        }

        if 'state' in vals:
            new_state = vals['state']

            for record in self:
                if new_state not in allowed_transitions[record.state]:
                    raise ValidationError(
                        f"Cannot change status from {record.state} to {new_state}."
                    )

        return super().write(vals)