from odoo import models, fields

class EquipmentCategory(models.Model):
    _name = 'equipment.category'
    _description = 'Kategori Alat'

    name = fields.Char(
        string = 'Nama Kategori',
        required = True
    )

    description = fields.Text(
        string = 'Deskripsi'
    )