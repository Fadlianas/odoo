from odoo import models, fields, api


class filiere(models.Model):
    _name = 'filiere'
    _description = 'Model filiere'

    ID_filiere = fields.Char(string='ID Filiere', required=True)
    code = fields.Char(string='Code', required=True)
    intitule = fields.Char(string='Intitule', required=True)
    cycle = fields.Char(string='Cycle', required=True)

    etudiant_ids = fields.One2many('etudiant', 'filiere_id', string='Etudiants')
    module_ids = fields.One2many('module', 'filiere_id', string='Modules')