# -*- coding: utf-8 -*-

from odoo import models, fields, api

class LogistiqueKPI(models.Model):
    _name = 'logistique.kpi'
    _description = 'Indicateur de Performance Logistique'
    
    name = fields.Char(string='Nom du KPI', required=True)
    description = fields.Text(string='Description')
    valeur_cible = fields.Float(string='Valeur cible')
    valeur_actuelle = fields.Float(string='Valeur actuelle')
    unite = fields.Char(string='Unité', default='%')
    solution_id = fields.Many2one('logistique.solution', string='Solution associée', ondelete='cascade')
    
    # Champ calculé pour la performance
    ecart = fields.Float(string='Écart (%)', compute='_compute_ecart', store=True)
    
    @api.depends('valeur_cible', 'valeur_actuelle')
    def _compute_ecart(self):
        for kpi in self:
            if kpi.valeur_cible != 0:
                kpi.ecart = ((kpi.valeur_actuelle - kpi.valeur_cible) / kpi.valeur_cible) * 100
            else:
                kpi.ecart = 0.0