# mp_account_report_partner_filename

Odoo 18 module that adds the selected customer name and report type to downloaded
partner report filenames.

## Reports covered

- Partner Ledger
- Customer Statement
- Follow-Up Report
- Aged Receivable
- Aged Payable

## Filename examples

For a partner named `ABCIS LTD`:

| Report | Downloaded filename |
|---|---|
| Partner Ledger | `ABCIS-LTD-partner-ledger.pdf` |
| Customer Statement | `ABCIS-LTD-customer-statement.pdf` |
| Follow-Up Report | `ABCIS-LTD-follow-up-report.pdf` |
| Aged Receivable | `ABCIS-LTD-aged-receivable.pdf` |
| Aged Payable | `ABCIS-LTD-aged-payable.pdf` |

The extension follows the export type (PDF, XLSX, etc.).

## Behaviour

- Uses the partners selected in the report's **Partners** filter.
- Sanitizes partner names for safe filenames.
- Joins multiple selected partners with `-and-`.
- Falls back to Odoo's default filename when no partner filter is applied.

## Installation

Add this repository to your Odoo addons path, then install
**MP Account Report Partner Filename** from Apps.

It depends on the Enterprise `account_reports` module.
