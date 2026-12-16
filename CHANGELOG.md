# Changelog - Neotec Invoice Capture

## 1.0.0 - 2026-12-16
First release under the Neotec name (Neotec Integrated Solutions, info@neotec.ai).
- **Reading:** KSA bilingual tax-invoice PDF reader, including descriptions that wrap over several lines, Arabic-only descriptions and bilingual de-duplication.
- **Bulk intake:** PDFs, ZIP and 7z archives, nested folders; non-PDF files are skipped; an already-uploaded file is detected by its content.
- **Company and direction:** detected from the seller and buyer VAT numbers against the company Tax ID.
- **Rules:** Journal Entry (line accounts), Payment Entry (bank / cash), Party Account (customer / supplier and receivable / payable account) and Item.
- **Documents created:** Journal Entry, Sales Invoice, Sales Order, Quotation, Delivery Note, Purchase Invoice, Purchase Order, Purchase Receipt, Supplier Quotation, Material Request, plus Payment Entry.
- **Duplicate control:** same file, same invoice no., same invoice no. already in ERPNext, same party and amount. Accept Warnings is limited to managers. Audit comments.
- **Drafts:** a draft created from a capture is updated when the capture is saved. A submitted one is locked, with Cancel & Edit.
- **Notifications:** for automatically created customers, suppliers, items and rules.
- **Review:** Invoice Capture Review report.
- **Moving from the previous AlphaX build:** handled on install with no data loss.
