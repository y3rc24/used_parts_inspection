# noinspection PyStatementEffect
{
    'name': 'Used Parts Inspection',
    'version': '15.0.1.0.0',
    'summary': 'Inspect and track used auto parts across salvage branches',
    'author': 'Khalid Batis',
    'category': 'Inventory',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/menu.xml',
        'views/part_inspection_views.xml',
        'data/inspection_data.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
