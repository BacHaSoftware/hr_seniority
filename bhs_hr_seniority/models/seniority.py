from datetime import date
from odoo import models, fields, api, _


class Bhseniority(models.Model):
    _inherit = 'hr.employee'

    seniority = fields.Char(string='Seniority', compute='_compute_seniority')
    joining_first_date = fields.Date(
        string='First Date',
        compute='_compute_joining_first_date',
        store=True,
        groups='hr.group_hr_user',
    )

    def _compute_seniority(self):
        for rec in self:
            today = date.today()
            if rec.joining_first_date:
                days = (today - rec.joining_first_date).days
                if days < 0:
                    rec.seniority = _('Not started')
                    continue
                year, month = days // 365, days % 365 // 30
                texts = []
                if year:
                    texts.append(_('1 year') if year == 1 else _('%s years', year))
                if month or not year:
                    texts.append(_('1 month') if month == 1 else _('%s months', month))
                rec.seniority = ' '.join(texts)
            else:
                rec.seniority = 'Not define'

    @api.depends('version_ids.contract_date_start')
    def _compute_joining_first_date(self):
        for employee in self:
            versions = employee.sudo().version_ids.filtered(
                lambda v: v.contract_date_start
            ).sorted(key=lambda v: v.contract_date_start)

            employee.joining_first_date = (
                versions[0].contract_date_start if versions else False
            )