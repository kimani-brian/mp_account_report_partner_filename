# -*- coding: utf-8 -*-
import re
import unicodedata

from odoo import models

REPORT_TYPE_BY_XMLID = {
    'account_reports.partner_ledger_report': 'partner-ledger',
    'account_reports.customer_statement_report': 'customer-statement',
    'account_reports.followup_report': 'follow-up-report',
    'account_reports.aged_receivable_report': 'aged-receivable',
    'account_reports.aged_payable_report': 'aged-payable',
}


class AccountReport(models.Model):
    _inherit = 'account.report'

    def _mp_get_partner_ledger_report_type(self, options):
        """Return the filename suffix for the Partner Ledger family."""
        report_ids = []
        for key in ('report_id', 'selected_variant_id'):
            value = options.get(key)
            try:
                value = int(value)
            except (TypeError, ValueError):
                continue
            if value not in report_ids:
                report_ids.append(value)
        if self.id not in report_ids:
            report_ids.append(self.id)

        report_type_by_id = {}
        for xmlid, report_type in REPORT_TYPE_BY_XMLID.items():
            report = self.env.ref(xmlid, raise_if_not_found=False)
            if report:
                report_type_by_id[report.id] = report_type

        for report_id in report_ids:
            if report_id in report_type_by_id:
                return report_type_by_id[report_id]
        return None

    @staticmethod
    def _mp_sanitize_filename_part(value):
        value = unicodedata.normalize('NFKD', value or '')
        value = value.encode('ascii', 'ignore').decode('ascii')
        value = re.sub(r'[^\w\s-]', ' ', value)
        value = re.sub(r'[\s_]+', '-', value)
        return value.strip('-.')

    def _mp_get_selected_partner_filename_part(self, options):
        partner_ids = options.get('partner_ids') or []
        ids = []
        for partner_id in partner_ids:
            try:
                partner_id = int(partner_id)
            except (TypeError, ValueError):
                continue
            if partner_id not in ids:
                ids.append(partner_id)
        if not ids:
            return None

        partners = self.env['res.partner'].with_context(active_test=False).browse(ids).exists()
        names = []
        for partner in partners:
            name = self._mp_sanitize_filename_part(partner.display_name or partner.name)
            if name and name not in names:
                names.append(name)
        if not names:
            return None

        partner_part = '-and-'.join(names)
        return partner_part[:120].rstrip('-.')

    def get_default_report_filename(self, options, extension):
        options = options or {}
        report_type = self._mp_get_partner_ledger_report_type(options)
        if report_type:
            partner_part = self._mp_get_selected_partner_filename_part(options)
            if partner_part:
                return f"{partner_part}-{report_type}.{extension}"
        return super().get_default_report_filename(options, extension)
