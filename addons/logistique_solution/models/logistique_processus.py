# -*- coding: utf-8 -*-

from odoo import models, fields

class LogistiqueProcessus(models.Model):
    _name = 'logistique.processus'
    _description = 'Processus Logistique'
    
    name = fields.Char(string='Nom du processus', required=True)
    type_processus = fields.Selection([
        ('approvisionnement', 'Approvisionnement'),
        ('production', 'Production'),
        ('distribution', 'Distribution'),
        ('retour', 'Retour/Reverse'),
        ('stock', 'Gestion des stocks')
    ], string='Type de processus', required=True)
    description = fields.Text(string='Description')
    problemes = fields.Text(string='Dysfonctionnements identifiés')
    solution_id = fields.Many2one('logistique.solution', string='Solution associée', ondelete='cascade')