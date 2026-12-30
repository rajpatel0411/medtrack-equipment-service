{
    'name': 'MedTrack Equipment Service',
    'version': '19.0.1.0.0',
    'depends': ['base'],
   'data': [
    'security/ir.model.access.csv',
    'views/equipment_views.xml',
    'views/customer_views.xml',
    'views/delivery_views.xml',
    'views/service_request_views.xml'
],
    'installable': True,
    'application': True,
}