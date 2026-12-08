from odoo import models, fields, api


class module(models.Model):
    _name = 'module'
    _description = 'Model module'

    code_module = fields.Char(string='Code Module', required=True)
    nom_module = fields.Char(string='Nom Module', required=True)
    description = fields.Text(string='Description')

    filiere_id = fields.Many2one('filiere', string='Filiere', ondelete='restrict')
    enseignant_ids = fields.Many2many('enseignant', string='Enseignants')