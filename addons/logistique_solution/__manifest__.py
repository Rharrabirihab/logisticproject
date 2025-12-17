{
    'name': 'logistique_solution',
    'version': '1.0',
    'summary': 'Module pour la conception de solutions logistiques intégrant SI',
    'description': """
        Module pour le TP de Management Logistique
        Permet de gérer la conception de solutions logistiques
        intégrant des systèmes d'information
    """,
    'category': 'Logistique',
    'author': 'Étudiante MGSI',
    'website': 'https://www.ensao.ma',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/menu.xml',
        'views/logistique_solution_view.xml',
        'views/logistique_kpi_view.xml',
        'views/logistique_processus_view.xml',
        'views/logistique_scenario_view.xml',
        'views/logistique_module_view.xml',
        #'report/report.xml',
        #'report/report_logistique_solution_template.xml',
     ],

    
    
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}