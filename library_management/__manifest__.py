{
    'name': 'Library Management',
    'version': '19.0.1.0.0',
    'summary': 'This module is used for managing library records',
    'sequence': 100,
    "author": 'Koderxprt Technologies Pvt',
    'description': """
This module is used for managing library records
    """,
    'category': 'Management',
    'website': 'https://www.google.com',
    'depends': ['account', 'sale_management'],
    # 'depends': [],
    'data': [
        'security/ir.model.access.csv',
        'views/book_type_views.xml',
        'views/library_management.xml',
        'views/library_menus.xml',
        'views/booking_data_views.xml',
        'views/book_views.xml',
        'views/shielf_views.xml',

    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
