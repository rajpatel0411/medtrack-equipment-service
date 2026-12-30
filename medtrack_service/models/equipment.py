
from odoo import models, fields

class Equipment(models.Model):
    _name = 'medtrack.equipment'
    _description = 'Medical Equipment'

    _unique_serial_number = models.Constraint(
        'UNIQUE(serial_number)',
        'Serial number must be unique!',
    )

    name = fields.Char(string='Equipment Name', required=True)
    serial_number = fields.Char(string='Serial Number', required=True)
    manufacturer = fields.Char(string='Manufacturer')
    purchase_date = fields.Date(string='Purchase Date')
    warranty_expiration = fields.Date(string='Warranty Expiration')

    status = fields.Selection([
        ('available', 'Available'),
        ('reserved', 'Reserved'),
        ('delivered', 'Delivered'),
        ('under_repair', 'Under Repair'),
        ('retired', 'Retired'),
    ],
        string='Status',
        default='available',
        required=True,
    )

    customer_id = fields.Many2one(
        'medtrack.customer',
        string='Customer',
    )
