from odoo import models, fields, api


class filiere(models.Model):
    _name = 'filiere'
    _description = 'Model filiere'

    ID_filiere = fields.Char(string='ID Filiere', required=True)
    code = fields.Char(string='Code', required=True)
    intitule = fields.Char(string='Intitule', required=True)
    cycle = fields.Char(string='Cycle', required=True)