# -*- coding: utf-8 -*-

from odoo import models, fields, api

class LogistiqueSolution(models.Model):
    _name = 'logistique.solution'
    _description = 'Solution Logistique'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    
    name = fields.Char(string='Nom', required=True, tracking=True)
    entreprise_id = fields.Many2one('res.partner', string='Client/Entreprise', required=True, domain=[('is_company', '=', True)])
    description = fields.Text(string='Description du projet', tracking=True)
    date_debut = fields.Date(string='Date de début', default=fields.Date.today, tracking=True)
    date_fin = fields.Date(string='Date de fin prévue', tracking=True)
    problemes = fields.Text(string='Problèmes')
    type_processus = fields.Char(string='Type de Processus')
    
    etat = fields.Selection([
        ('en_analyse', 'En analyse'),
        ('en_conception', 'En conception'),
        ('en_test', 'En test'),
        ('en_production', 'En production'),
        ('termine', 'Terminé')
    ], string='État', default='en_analyse', tracking=True)
    
    # Relations avec les autres modèles
    processus_ids = fields.One2many('logistique.processus', 'solution_id', string='Processus logistiques')
    module_ids = fields.Many2many('logistique.module', string='Modules SI proposés')
    kpi_ids = fields.One2many('logistique.kpi', 'solution_id', string='Indicateurs de performance')
    scenario_ids = fields.One2many('logistique.scenario', 'solution_id', string='Scénarios de simulation')
    
    # Fichiers
    fichier_cahier_charges = fields.Binary(string='Cahier des charges', attachment=True)
    fichier_cahier_charges_name = fields.Char(string='Nom du fichier')
    schema_flux = fields.Binary(string='Schéma des flux', attachment=True)
    schema_flux_name = fields.Char(string='Nom du schéma')
    
    # Champs calculés
    nb_processus = fields.Integer(string='Nombre de processus', compute='_compute_nb_processus', store=False)
    nb_modules = fields.Integer(string='Nombre de modules', compute='_compute_nb_modules', store=False)
    
    @api.depends('processus_ids')
    def _compute_nb_processus(self):
        for record in self:
            record.nb_processus = len(record.processus_ids)
    
    @api.depends('module_ids')
    def _compute_nb_modules(self):
        for record in self:
            record.nb_modules = len(record.module_ids)
    
    # Méthodes pour changer l'état
    def action_mark_conception(self):
        self.write({'etat': 'en_conception'})
    
    def action_mark_test(self):
        self.write({'etat': 'en_test'})
    
    def action_mark_production(self):
        self.write({'etat': 'en_production'})
    
    def action_mark_termine(self):
        self.write({'etat': 'termine'})
    
    # Méthodes pour ouvrir les vues liées
    def action_open_processus(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Processus',
            'res_model': 'logistique.processus',
            'view_mode': 'list,form',
            'domain': [('solution_id', '=', self.id)],
            'context': {'default_solution_id': self.id},
        }
    
    def action_open_modules(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Modules SI',
            'res_model': 'logistique.module',
            'view_mode': 'list,form',
            'domain': [('solution_ids', 'in', [self.id])],
        }