# -*- coding: utf-8 -*-
{
    'name': 'MP Account Report Partner Filename',
    'version': '18.0.1.1.0',
    'category': 'Accounting/Accounting',
    'summary': 'Include the selected customer and report type in exported partner report filenames',
    'description': """
        When exporting a Partner Ledger, Customer Statement, Follow-Up Report,
        Aged Receivable or Aged Payable report for a selected customer, include
        the customer name and report type in the downloaded filename, e.g.
        ABCIS-LTD-partner-ledger.pdf or ABCIS-LTD-aged-receivable.pdf.
    """,
    'author': 'Cidervine',
    'depends': ['account_reports'],
    'data': [],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
