# -*- coding: utf-8 -*-
{
    'name': 'DOMINGO_ADDON',
    'version': '1.0',
    'category': 'Tools',
    'author': 'Domingo Melián',
    'maintainer': 'Domingo Melián',
    'summary': 'This is a test of creating a new addon',
    'Description': '''
====================
MÓDULO DOMINGO_ADDON
====================

This is a testing addon for praticing

You must use ReStructuredText, that is something similar to markdown, to specify the description.
''',
    'license': 'LGPL-3',
    'depends':[
        'base',
    ],
    'data':[
        'security/ir.model.access.csv',
        'views/domaddon_views.xml',
        'views/domaddon_menus.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}