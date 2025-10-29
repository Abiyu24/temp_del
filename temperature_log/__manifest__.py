{
    'name': 'Temperature Log Register',
    'version': '1.0',
    'summary': 'Manage daily temperature readings',
    'category': 'Tools',
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'depends': ['base','stock'],
    'data': [

        'security/temperature_security.xml',
        'security/ir.model.access.csv',
        'views/temperature_log_views.xml',
        'data/temperature_log_sequance.xml',
        'report/temperature_log_report.xml',
        'report/temperature_log_reports.xml',

    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}