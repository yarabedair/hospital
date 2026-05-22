{
    'name': 'Hospital Management',
    'version': '1.0',
    'category': 'Health',
    'summary': 'Module for hospital patient registration and CRM',
    'description': 'This module manages patient registration, doctors and services',
    'author': 'Yara Bedair',
    'sequence': 0,
    'depends': ['base', 'mail', 'account', 'stock', 'contacts'],
    'data': [
        'security/ir.model.access.csv',
        'views/patients.xml',
        'views/doctors.xml',
        'views/registration.xml',
        'views/menus.xml',
        'views/account.xml',
        'views/journal.xml',

    ],
    'assets': {
        'web.assets_backend': [
            'hospital/static/src/css/hospital_tree.scss',
        ],
    },
    'application': True,
    'installable': True,
}