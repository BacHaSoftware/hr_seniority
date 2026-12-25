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
        self.assertEqual(employee.seniority, '1 year 1 month')

    def test_seniority_text(self):
        employee = self.env['hr.employee'].create({'name': 'Market Seniority Text'})
        self.assertEqual(employee.seniority, 'Not define')
        for days, expected in (
            (-18, 'Not started'), (-1, 'Not started'),
            (0, '0 months'), (29, '0 months'), (30, '1 month'), (60, '2 months'), (364, '12 months'),
            (365, '1 year'), (394, '1 year'), (395, '1 year 1 month'), (455, '1 year 3 months'),
            (730, '2 years'), (760, '2 years 1 month'), (790, '2 years 2 months'),
        ):
            with self.subTest(days=days):
                employee.version_id.contract_date_start = fields.Date.today() - timedelta(days=days)
                employee.invalidate_recordset()
                self.assertEqual(employee.seniority, expected)

    def test_seniority_text_vietnamese(self):
        self.env['res.lang']._activate_lang('vi_VN')
        employee = self.env['hr.employee'].with_context(lang='vi_VN').create({'name': 'Market Seniority Vietnamese'})
        for days, expected in (
            (-1, 'Chưa bắt đầu'), (0, '0 tháng'), (30, '1 tháng'), (60, '2 tháng'),
            (365, '1 năm'), (395, '1 năm 1 tháng'), (455, '1 năm 3 tháng'),
            (730, '2 năm'), (760, '2 năm 1 tháng'), (800, '2 năm 2 tháng'),
        ):
            with self.subTest(days=days):
                employee.version_id.contract_date_start = fields.Date.today() - timedelta(days=days)
                employee.invalidate_recordset()
                self.assertEqual(employee.seniority, expected)
