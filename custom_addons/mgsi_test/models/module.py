from odoo import models, fields, api


class module(models.Model):
    _name = 'module'
    _description = 'Model module'

    code_module = fields.Char(string='Code Module', required=True)
    nom_module = fields.Char(string='Nom Module', required=True)
    description = fields.Text(string='Description')