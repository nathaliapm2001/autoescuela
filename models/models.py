# -*- coding: utf-8 -*-

from odoo import models, fields, api


# Modelo Autoescuela
class  Autoescuela(models.Model):
    
    _name = 'autoescuela.autoescuela'
    _description = 'Autoescuela'
    
    name = fields.Char(string='Nombre' , required=True)
    
    domicilio = fields.Char(string='Domicilio')
    
    localidad = fields.Char(string='Localidad')
    
    provincia = fields.Char(string='Provincia')
    
    contacto = fields.Char(string='Telefono de contacto')
    
    profesor_ids = fields.One2many(
        'autoescuela.profesor',
        'autoescuela_id',
        string='Profesores'
    )
    
    alumno_ids = fields.One2many(
        'autoescuela.alumno',
        'autoescuela_id',
        string='Alumnos'
    )
    
    examen_ids = fields.Many2many(
        'autoescuela.examen',
        'autoescuela_examen_rel',
        'autoescuela_id',
        'examen_id',
        string ='Examenes'
    )
    
    
class  Profesor(models.Model):
    
    _name = 'autoescuela.profesor'
    _description = 'Profesor'
    
    name = fields.Char(string='Nombre y Apellidos' , required=True)
    
    dni = fields.Char(string='DNI', required=True)
    
    coche = fields.Char(string='Coche')
    
    matricula = fields.Char(string='Matricula del coche')
    
    incorporacion = fields.Date(string='Fecha de incorporacion')
    
    antiguedad = fields.Integer(string='Antiguedad',
                                 compute='_calcular_antiguedad')
    
    autoescuela_id = fields.Many2one(
        'autoescuela.autoescuela',
        string='Autoescuela'
    )
    
    alumno_ids = fields.One2many(
        'autoescuela.alumno',
        'profesor_id',
        string = 'Alumnos'
    )
    
    #Calcular los años de antiguedad
    @api.depends('incorporacion')
    def _calcular_antiguedad(self):
        
        hoy = fields.Date.today()
        
        for profesor in self:
            
            if profesor.incorporacion:
                fecha = profesor.incorporacion
                
                anios = hoy.year - fecha.year
                
                if (hoy.month, hoy.day) < (fecha.month, fecha.day):
                    anios = anios -1 
                    
                profesor.antiguedad = max(0, anios)
                
            else:
                profesor.antiguedad = 0
 
 #evitar profesores con el mismo DNI

    _sql_constraints = [(
     'dni_profesor_unico',
     'UNIQUE(dni)',
     'Ya existe un profesor con ese DNI'
 )]   

class  Alumno(models.Model):
    
    _name = 'autoescuela.alumno'
    _description = 'Alumno'
    
    name = fields.Char(string='Nombre y Apellidos' , required=True)
    
    dni = fields.Char(string='DNI', required=True)
    
    domicilio = fields.Char(string='Domicilio')
    
    matricula = fields.Char(string='Numero de mattricula', required=True)
    
    autoescuela_id = fields.Many2one(
        'autoescuela.autoescuela',
        string='Autoescuela'
    )
    
    profesor_id = fields.Many2one(
        'autoescuela.profesor',
        string = 'Profesor'
    )
    
    examen_ids = fields.One2many(
        'autoescuela.examen',
        'alumno_id',
        string = 'Examenes'
    )

    _sql_constraints =[(
    'matricula_alumno_unica',
    'UNIQUE(matricula)',
    'Ya existe un alumno con esa matricula'
)]

class  Examen(models.Model):
    
    _name = 'autoescuela.examen'
    _description = 'Examen'
    
    name = fields.Char(string='Codigo del examen' , readonly=True,
                       default='Autogenerado',
                       copy=False)
    
    fecha = fields.Date(string='Fecha del examen')
    
    moneda_id = fields.Many2one('res.currency',
                                string='Moneda',
                                default=lambda self: self.env.ref('base.EUR'))
    
    precio = fields.Monetary(
        string='Precio del examen', 
        currency_field='moneda_id'
    )
    
    clases = fields.Integer(string='Numero de clases')
    
    carnet = fields.Char(
        string='Tipo de carnet',
        help='Tipos recomendados: AM, A1, A2, A, B, C y D'
    )
    
    aprobado = fields.Boolean(string='Aprobado', default=False)
    
    alumno_id = fields.Many2one(
        'autoescuela.alumno',
        string = 'Alumno'
    )
    
    autoescuela_ids = fields.Many2many(
        'autoescuela.autoescuela',
        'autoescuela_examen_rel',
        'examen_id',
        'autoescuela_id',
        string='Autoescuelas'
    )
    
    @api.model_create_multi
    def create(self, vals_list):
        
        for vals in vals_list:
            
            if not vals.get('name') or vals.get('name') == 'Autogenerado':
                
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'autoescuela.examen'
                )
                
        return super().create(vals_list)
    
    @api.depends('name', 'carnet')
    def _compute_display_name(self):
        
        for examen in self:
            
            examen.display_name=(
                f'Codigo Examen: {examen.name} - Carnet: {examen.carnet or ""}'
            )