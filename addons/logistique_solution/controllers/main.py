# -*- coding: utf-8 -*-
from odoo import http, _
from odoo.http import request
import json

class LogistiqueSolutionController(http.Controller):
    """Contrôleur pour la gestion des solutions logistiques"""

    # ============ Routes Solutions ============
    @http.route('/logistique/solutions/list', auth='public', website=True)
    def list_solutions(self, **kwargs):
        """Affiche la liste des solutions logistiques"""
        solutions = request.env['logistique.solution'].search([])
        entreprises = request.env['res.partner'].search([('is_company', '=', True)])
        
        return request.render('logistique_solution.liste_solutions_template', {
            'solutions': solutions,
            'entreprises': entreprises,
        })

    @http.route('/logistique/solutions/<model("logistique.solution"):solution>', 
                auth='public', website=True)
    def solution_detail(self, solution, **kwargs):
        """Affiche le détail d'une solution logistique"""
        return request.render('logistique_solution.detail_solution_template', {
            'solution': solution,
            'processus': solution.processus_ids,
            'kpis': solution.kpi_ids,
            'scenarios': solution.scenario_ids,
            'modules': solution.module_ids,
        })

    # ============ Routes Processus ============
    @http.route('/logistique/processus/list', auth='public', website=True)
    def list_processus(self, **kwargs):
        """Affiche la liste des processus logistiques"""
        processus = request.env['logistique.processus'].search([])
        solutions = request.env['logistique.solution'].search([])
        
        return request.render('logistique_solution.liste_processus_template', {
            'processus': processus,
            'solutions': solutions,
        })

    @http.route('/logistique/processus/<model("logistique.processus"):processus>',
                auth='public', website=True)
    def processus_detail(self, processus, **kwargs):
        """Affiche le détail d'un processus"""
        return request.render('logistique_solution.detail_processus_template', {
            'processus': processus,
            'solution': processus.solution_id,
        })

    # ============ Routes KPI ============
    @http.route('/logistique/kpi/list', auth='public', website=True)
    def list_kpis(self, **kwargs):
        """Affiche la liste des KPI"""
        kpis = request.env['logistique.kpi'].search([])
        solutions = request.env['logistique.solution'].search([])
        
        return request.render('logistique_solution.liste_kpis_template', {
            'kpis': kpis,
            'solutions': solutions,
        })

    # ============ Routes API REST ============
    @http.route('/api/logistique/solutions', type='http', auth='public', methods=['GET'], csrf=False)
    def api_solutions(self, **kwargs):
        """API REST pour obtenir la liste des solutions en JSON"""
        solutions = request.env['logistique.solution'].search([])
        
        result = []
        for solution in solutions:
            result.append({
                'id': solution.id,
                'name': solution.name,
                'entreprise': solution.entreprise_id.name if solution.entreprise_id else '',
                'etat': solution.etat,
                'description': solution.description,
                'nb_processus': solution.nb_processus,
                'nb_modules': solution.nb_modules,
            })
        
        return http.Response(
            json.dumps({'solutions': result}),
            content_type='application/json;charset=utf-8',
            status=200
        )

    @http.route('/api/logistique/solution/<int:solution_id>', 
                type='http', auth='public', methods=['GET'], csrf=False)
    def api_solution_detail(self, solution_id, **kwargs):
        """API REST pour obtenir le détail d'une solution"""
        solution = request.env['logistique.solution'].browse(solution_id)
        if not solution.exists():
            return http.Response(
                json.dumps({'error': 'Solution non trouvée'}),
                content_type='application/json;charset=utf-8',
                status=404
            )
        
        # Préparer les données des processus
        processus_data = []
        for p in solution.processus_ids:
            processus_data.append({
                'id': p.id,
                'name': p.name,
                'type': p.type_processus,
                'description': p.description,
                'problemes': p.problemes,
            })
        
        # Préparer les données des KPI
        kpis_data = []
        for kpi in solution.kpi_ids:
            kpis_data.append({
                'id': kpi.id,
                'name': kpi.name,
                'valeur_cible': kpi.valeur_cible,
                'valeur_actuelle': kpi.valeur_actuelle,
                'unite': kpi.unite,
                'ecart': kpi.ecart,
            })
        
        # Préparer les données des scénarios
        scenarios_data = []
        for s in solution.scenario_ids:
            scenarios_data.append({
                'id': s.id,
                'name': s.name,
                'type': s.type_scenario,
                'description': s.description,
                'solution_proposee': s.solution_proposee,
            })
        
        result = {
            'id': solution.id,
            'name': solution.name,
            'entreprise': solution.entreprise_id.name if solution.entreprise_id else '',
            'etat': solution.etat,
            'description': solution.description,
            'date_debut': str(solution.date_debut) if solution.date_debut else '',
            'date_fin': str(solution.date_fin) if solution.date_fin else '',
            'processus': processus_data,
            'kpis': kpis_data,
            'scenarios': scenarios_data,
        }
        
        return http.Response(
            json.dumps(result),
            content_type='application/json;charset=utf-8',
            status=200
        )

    # ============ Routes Formulaires ============
    @http.route('/logistique/solution/new', auth='user', website=True)
    def new_solution_form(self, **kwargs):
        """Formulaire pour créer une nouvelle solution"""
        entreprises = request.env['res.partner'].search([('is_company', '=', True)])
        modules = request.env['logistique.module'].search([])
        
        return request.render('logistique_solution.new_solution_template', {
            'entreprises': entreprises,
            'modules': modules,
        })

    @http.route('/logistique/solution/create', type='http', auth='user', 
                website=True, methods=['POST'])
    def create_solution(self, **post):
        """Crée une nouvelle solution depuis le formulaire web"""
        # Récupération des données
        name = post.get('name')
        entreprise_id = post.get('entreprise_id')
        description = post.get('description')
        
        # Création de la solution
        solution = request.env['logistique.solution'].create({
            'name': name,
            'entreprise_id': int(entreprise_id) if entreprise_id else False,
            'description': description,
        })
        
        # Redirection vers la page de détail
        return request.redirect(f'/logistique/solutions/{solution.id}')

    # ============ Routes Statistiques ============
    @http.route('/logistique/dashboard', auth='public', website=True)
    def dashboard(self, **kwargs):
        """Tableau de bord des solutions logistiques"""
        solutions = request.env['logistique.solution'].search([])
        
        # Statistiques par état
        stats_etat = {
            'en_analyse': len(solutions.filtered(lambda s: s.etat == 'en_analyse')),
            'en_conception': len(solutions.filtered(lambda s: s.etat == 'en_conception')),
            'en_production': len(solutions.filtered(lambda s: s.etat == 'en_production')),
            'termine': len(solutions.filtered(lambda s: s.etat == 'termine')),
        }
        
        # Top 5 entreprises
        entreprises_stats = {}
        for solution in solutions:
            entreprise = solution.entreprise_id.name
            if entreprise in entreprises_stats:
                entreprises_stats[entreprise] += 1
            else:
                entreprises_stats[entreprise] = 1
        
        top_entreprises = sorted(entreprises_stats.items(), key=lambda x: x[1], reverse=True)[:5]
        
        return request.render('logistique_solution.dashboard_template', {
            'total_solutions': len(solutions),
            'stats_etat': stats_etat,
            'top_entreprises': top_entreprises,
            'recent_solutions': solutions.sorted(key='date_debut', reverse=True)[:5],
        })