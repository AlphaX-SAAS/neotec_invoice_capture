app_name = "neotec_invoice_capture"
app_title = "Neotec Invoice Capture"
app_publisher = "Neotec Integrated Solutions"
app_description = "Reads KSA tax invoice and business document PDFs and creates Journal Entries, invoices, orders, receipts and payments using rules"
app_email = "info@neotec.ai"
app_license = "Proprietary"
app_version = "1.0.0"

required_apps = ["erpnext"]

add_to_apps_screen = [
    {
        "name": "neotec_invoice_capture",
        "logo": "/assets/neotec_invoice_capture/images/logo.svg",
        "title": "Invoice Capture",
        "route": "/app/invoice-capture",
    }
]

after_install = "neotec_invoice_capture.install.after_install"
after_migrate = "neotec_invoice_capture.install.after_migrate"

_TARGET_DOCTYPES = [
    "Journal Entry", "Sales Invoice", "Sales Order", "Quotation", "Delivery Note", "Purchase Invoice",
    "Purchase Order", "Purchase Receipt", "Supplier Quotation", "Material Request",
]

doc_events = {
    **{
        dt: {
            "on_cancel": "neotec_invoice_capture.engine.on_target_cancel",
            "on_trash": "neotec_invoice_capture.engine.on_target_cancel",
        }
        for dt in _TARGET_DOCTYPES
    },
    "Payment Entry": {
        "on_cancel": "neotec_invoice_capture.engine.on_payment_entry_cancel",
        "on_trash": "neotec_invoice_capture.engine.on_payment_entry_cancel",
    },
}
