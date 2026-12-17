from datetime import timedelta

from odoo import fields
from odoo.tests import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestSeniority(TransactionCase):
    def test_first_contract_date_drives_seniority(self):
        employee = self.env['hr.employee'].create({'name': 'Market Seniority Employee'})
        start = fields.Date.today() - timedelta(days=400)
        employee.version_id.contract_date_start = start
        employee.invalidate_recordset()
        self.assertEqual(employee.joining_first_date, start)
        self.assertIn('1 years', employee.seniority)
