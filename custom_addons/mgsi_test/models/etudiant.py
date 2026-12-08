from odoo import models, fields, api


class enseignant(models.Model):
    _name = 'enseignant'
    _description = 'Model enseignant'

    ID_enseignant = fields.Char(string='ID Enseignant', required=True)
    nom = fields.Char(string='Nom', required=True)    
    prenom = fields.Char(string='Prenom', required=True)
    email = fields.Char(string='Email', required=True)
    tel = fields.Char(string='Telephone', required=True)
    ville = fields.Char(string='Ville', required=True)
    image = fields.Binary(string='Image')
    specialite = fields.Char(string='Specialite', required=True)

    filiere_id = fields.Many2one('filiere', string='Filiere', ondelete='restrict')