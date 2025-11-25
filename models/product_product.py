from odoo import models, fields, api

class ProductProduct(models.Model):
    _inherit = 'product.product'

    x_supplier_ref = fields.Char(string='Supplier Reference')

    @api.model
    def _name_search(self, name='', args=None, operator='ilike', limit=100, order=None):
        args = args or []
        domain = []

        if name:
            domain = ['|', '|',
                      ('name', operator, name),
                      ('default_code', operator, name),
                      ('product_tmpl_id.x_supplier_ref', operator, name)]

        return self._search(domain + args, limit=limit, order=order)