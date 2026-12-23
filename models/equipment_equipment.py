from odoo import models, fields

class EquipmentEquipment(models.Model):
    _name = 'equipment.equipment'
    _description = 'Peralatan'

    name = fields.Char(
        string = 'Nama Alat',
        required = True
    )

    code = fields.Char(
        string = 'ID Alat',
        required = True
    )

    category_id = fields.Many2one(
        'equipment.category',
        string = 'Kategori'
    )

    stock_total = fields.Integer(
        string = 'Total Stok',
        default = 1
    )

    description = fields.Text(
        string = 'Deskripsi'
    )