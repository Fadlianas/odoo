from odoo import models, fields, api


class etudiant(models.Model):
    _name = 'enseignant'
    _description = 'Model enseignant'
    
    num_apoge = fields.Char(string='Numero Apogee', required=True)
    nom = fields.Char(string='Nom', required=True)    
    prenom = fields.Char(string='Prenom', required=True)
    email = fields.Char(string='Email', required=True)
    tel = fields.Char(string='Telephone', required=True)
    ville = fields.Char(string='Ville', required=True)
    image = fields.Binary(string='Image')

    module_ids = fields.Many2many('module', string='Modules')
    