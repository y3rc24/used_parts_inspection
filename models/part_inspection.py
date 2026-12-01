from datetime import date

from odoo import api, fields, models


class UsedPartInspection(models.Model):
    _name = 'used.part.inspection'
    _description = 'Used Part Inspection'
    _order = 'inspection_date desc, id desc'

    name = fields.Char(string='Part Name', required=True)
    reference = fields.Char(string='Reference', required=True, copy=False)
    part_number = fields.Char(string='Part Number')

    car_brand = fields.Selection([
        ('toyota', 'Toyota'),
        ('hyundai', 'Hyundai'),
        ('nissan', 'Nissan'),
        ('kia', 'Kia'),
        ('ford', 'Ford'),
        ('chevrolet', 'Chevrolet'),
        ('gmc', 'GMC'),
        ('lexus', 'Lexus'),
        ('honda', 'Honda'),
        ('mazda', 'Mazda'),
        ('mitsubishi', 'Mitsubishi'),
        ('isuzu', 'Isuzu'),
        ('dodge', 'Dodge'),
        ('other', 'Other'),
    ], string='Car Brand', required=True)
    car_model = fields.Char(string='Car Model')
    car_year = fields.Selection(selection='_get_year_selection', string='Model Year')

    condition = fields.Selection([
        ('excellent', 'Excellent'),
        ('good', 'Good'),
        ('fair', 'Fair'),
        ('scrap', 'Scrap'),
    ], string='Condition', required=True, default='good')
    branch = fields.Selection([
        ('branch_1', 'Al-Sulay - Branch 1'),
        ('branch_2', 'Al-Sulay - Branch 2'),
    ], string='Branch', required=True)

    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.context_today)
    inspector = fields.Char(string='Inspected By')
    price = fields.Float(string='Expected Price (SAR)')
    is_available = fields.Boolean(string='Available for Sale', default=True)
    notes = fields.Text(string='Inspection Notes')

    @api.model
    def _get_year_selection(self):
        current_year = date.today().year
        return [(str(year), str(year)) for year in range(current_year + 1, 1989, -1)]