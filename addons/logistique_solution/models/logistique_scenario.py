from odoo import models, fields

class LogistiqueScenario(models.Model):
    _name = 'logistique.scenario'
    _description = 'Scénario de Simulation'
    
    name = fields.Char(string='Nom du scénario', required=True)
    type_scenario = fields.Selection([
        ('rupture_stock', 'Rupture de stock'),
        ('commande_urgente', 'Commande urgente'),
        ('retard_livraison', 'Retard de livraison'),
        ('produit_sensible', 'Traçabilité produit sensible'),
        ('optimisation', 'Optimisation des flux')
    ], string='Type de scénario', required=True)
    description = fields.Text(string='Description détaillée')
    solution_proposee = fields.Text(string='Solution proposée')
    solution_id = fields.Many2one('logistique.solution', string='Solution associée', ondelete='cascade')