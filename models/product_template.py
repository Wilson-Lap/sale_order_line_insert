from odoo import models, fields


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    x_supplier_ref = fields.Char(string='Supplier Reference')
