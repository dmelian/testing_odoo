# -*- coding: utf-8 -*-

from odoo import api, models, fields

class ModelOne( models.Model ):
    _name = "model.one"
    # el modelo debe tener . en lugar de _ para separar palabras. 
    _description = "First model for testing"

    string1 = fields.Char()
    string2 = fields.Char()
    real1 = fields.Float()
    integer1 = fields.Integer()
    #    currency1 = fields.Monetary() necesita un campo currency_id para definir decimales
    bool1= fields.Boolean()
    texto1= fields.Text()
    date1= fields.Date()
    time1= fields.Datetime()
    selection1= fields.Selection([ 
        ('sel_A', 'Selection A'),
        ('sel_B', 'Selection B'),
        ('sel_C', 'Selection C'),
        ('sel_D', 'Selection D'),
    ], string= "Selection")

