# report/report.py
from odoo import models

class ReportLogistiqueSolution(models.AbstractModel):
    _name = 'report.logistique_solution.report_logistique_solution'
    _description = 'Rapport solution logistique'

    def _get_report_values(self, docids, data=None):
        docs = self.env['logistique.solution'].browse(docids)
        return {
            'doc_ids': docids,
            'doc_model': 'logistique.solution',
            'docs': docs,
        }
