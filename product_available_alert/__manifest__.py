

{
    'name': 'Available Product Alert',
    'version': '14.0.0.0',
    'category': 'Product',
    'sequence': 1,
    'summary': 'Trigger an alert when the producto is not available in a wherehouse location.',
    'description': """
Trigger an alert when the producto is not available in a location.
    """,
    'website': 'http://github.com/garzo94',
    'author': 'Alexander Garzo',
    'depends': ['product',"stock"],
    'data': [
        'views/inventory_config_settings.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': True,
}
