from odoo import models, fields
# Import Odoo's model framework and field definitions

# Define a new Odoo model for MedTrack customers
class Customer(models.Model):

    # Technical name used by Odoo to identify this model
    _name = 'medtrack.customer'

    # Human-readable description of the model
    _description = 'Customer Information'

    # Customer or hospital name
    # required=True means the field cannot be left empty
    name = fields.Char(string='Customer Name', required=True)

    # Customer category with predefined choices
    # First value is stored in the database; second is displayed to users
    customer_type = fields.Selection([
        ('hospital', 'Hospital'),
        ('clinic', 'Clinic'),
        ('diagnostic_center', 'Diagnostic Center'),
        ('other', 'Other'),
    ], string='Customer Type', required=True)

    # Name of the main person we communicate with at the customer
    contact_person = fields.Char(string='Contact Person')

    # Controls whether the customer record is active or archived
    # New customer records are active by default
    active = fields.Boolean(string='Active', default=True)

    # Customer's phone number
    # Char is used because phone numbers may contain +, spaces or leading zeros
    customer_phone = fields.Char(string='Customer Phone')

    # Customer's preferred communication channel
    # This stores the preference, not the actual phone number or email
    contact_method = fields.Selection([
        ('phone', 'Phone'),
        ('email', 'Email'),
    ], string='Preferred Contact Method', required=True)

    # Customer's actual email address
    email = fields.Char(string='Email Address')

   
    # Customer's physical address
    street = fields.Char(string='Street Address')
    city = fields.Char(string='City')
    state = fields.Char(string='State')
    zip = fields.Char(string='Postal Code')
    country = fields.Char(string='Country')

    # All equipment linked to this customer
    equipment_ids = fields.One2many(
        'medtrack.equipment',
        'customer_id',
        string='Equipment',
    )
