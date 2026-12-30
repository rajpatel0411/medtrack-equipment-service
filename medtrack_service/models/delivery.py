from odoo import models, fields


class Delivery(models.Model):
    _name = 'medtrack.delivery'
    _description = 'Equipment Delivery'
    _order = 'delivery_date desc'

    name = fields.Char(
        string='Delivery Reference',
        required=True,
    )

    customer_id = fields.Many2one(
        'medtrack.customer',
        string='Customer',
        required=True,
    )

    delivery_date = fields.Date(
        string='Delivery Date',
        required=True,
        default=fields.Date.today,
    )

    equipment_ids = fields.Many2many(
        'medtrack.equipment',
        string='Equipment',
        required=True,
    )

    notes = fields.Text(
        string='Delivery Notes',
    )

    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('delivered', 'Delivered'),
            ('cancelled', 'Cancelled'),
        ],
        string='Status',
        default='draft',
        required=True,
    )
