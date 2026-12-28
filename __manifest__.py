# -*- coding: utf-8 -*-
{
    'name': "autoescuela",

    'summary': "Gestion de una autoescuela",

    'description': """
        Aplicacion para gestionar autoescuelas,
        profesores, alumnos y examenes.
    """,

    'author': 'Nathalia Piñera',
    

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Education',
    'version': '17.0.1.0.0',
    'license': 'LGPL-3',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
 'data': [
    'security/autoescuela_security.xml',
    'security/ir.model.access.csv',
    'data/autoescuela_sequence.xml',

    # Vistas
    'views/autoescuela_autoescuela_view.xml',
    'views/autoescuela_profesor_view.xml',
    'views/autoescuela_alumno_view.xml',
    'views/autoescuela_examen_view.xml',

    # Menus
    'views/autoescuela_menus.xml',
    
    #informes
    'reports/autoescuela_alumno_report.xml',
    'reports/autoescuela_autoescuela_report.xml',
    'reports/autoescuela_examen_report.xml',
    'reports/autoescuela_profesor_report.xml',
],
 
 'installable':True,
 'application':True,
 'auto_install':False,
}

