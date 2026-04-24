import logging
import datetime

class BankProcessor:
    def __init__(self, sheets_client):
        self.sheets_client = sheets_client
        self.logger = logging.getLogger(__name__)

    def get_form_data(self):
        """Retrieve all rows from the worksheet."""
        worksheet = self.sheets_client.get_worksheet()
        if not worksheet:
            return []
        
        # Assume first row is header
        # Returns list of dicts: [{'Content': 'ABC', 'Status': 'Pending', ...}]
        try:
            return worksheet.get_all_records()
        except Exception as e:
            self.logger.error(f"Failed to get records from worksheet: {e}")
            return []

    def match_transaction(self, transaction, form_data):
        """
        Match a transaction description with form data.
        Returns the matching row (dict) and its index (1-indexed for row update).
        """
        txn_content = str(transaction.get('description', '')).strip().lower()
        
        for idx, row in enumerate(form_data, start=2): # Headers are row 1
            form_content = str(row.get('Content', '')).strip().lower()
            
            # Simple matching: the transfer content must contain the form content or vice-versa
            # Or exact match if that's safer. Let's start with careful inclusion.
            if form_content and (form_content in txn_content or txn_content in form_content):
                if row.get('Status') != "Đã thanh toán":
                   return row, idx
        
        return None, None

    def mark_as_paid(self, row_index):
        """Update the status of a specific row in the sheet."""
        worksheet = self.sheets_client.get_worksheet()
        if not worksheet:
            return False
        
        try:
            # Assume 'Status' is Column B (2) and 'Paid At' is Column C (3)
            # You might need to adjust this based on the actual sheet structure
            # We'll use find or fixed columns for simplicity here.
            # Let's find the 'Status' header first.
            headers = worksheet.row_values(1)
            status_col = headers.index('Status') + 1 if 'Status' in headers else 2
            
            worksheet.update_cell(row_index, status_col, "Đã thanh toán")
            
            # Add timestamp if 'Paid At' exists
            if 'Paid At' in headers:
                paid_at_col = headers.index('Paid At') + 1
                now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                worksheet.update_cell(row_index, paid_at_col, now)
                
            return True
        except Exception as e:
            self.logger.error(f"Failed to update row {row_index}: {e}")
            return False
