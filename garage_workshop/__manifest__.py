{
    'name': 'Garage Workshop',
    'version': '19.0.1.0.0',
    'summary': 'This module is used for managing library records',
    'sequence': 100,
    "author": 'Koderxprt Technologies Pvt',
    'description': """
This module is used for managing library records
    """,
    'category': 'workshop',
    'website': 'https://www.google.com',
    'depends': ['base','mail','sale', 'contacts'],
    'data': [
        'security/ir.model.access.csv',
        'views/garage_mechanic_views.xml',
        'views/garage_repair_job_views.xml',
        'views/garage_workshop.xml',
        'views/garage_vehicle_views.xml',
        'views/garage_repair_job_line_views.xml',
        'views/service_types_views.xml',
        'views/open_jobs_views.xml',
        'views/in_progress_views.xml',
        'views/ready_for_pickup_views.xml',
        'views/menu.xml',

    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
