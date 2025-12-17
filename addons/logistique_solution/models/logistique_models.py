from odoo import models, fields

class LogistiqueModule(models.Model):
    _name = 'logistique.module'
    _description = 'Module SI Logistique'
    _rec_name = 'nom_technique'
    
    nom_technique = fields.Char(string='Nom technique', required=True)
    nom_affichage = fields.Char(string='Nom d\'affichage', required=True)
    technologie = fields.Selection([
        ('erp', 'ERP (Odoo)'),
        ('wms', 'WMS'),
        ('tms', 'TMS'),
        ('iot', 'IoT'),
        ('blockchain', 'Blockchain'),
        ('ia', 'IA/Data Analytics'),
        ('rfid', 'RFID')
    ], string='Technologie', required=True)
    fonctionnalite = fields.Text(string='Fonctionnalités principales')
    solution_ids = fields.Many2many('logistique.solution', string='Solutions utilisant ce module')