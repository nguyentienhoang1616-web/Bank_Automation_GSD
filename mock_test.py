import logging
from processor import BankProcessor

# Mocking the clients
class MockBankAPI:
    def fetch_transactions(self, limit=10):
        return [
            {'id': 'TXN123', 'description': 'DONHANG001 chuyen khoan', 'amount': 100000},
            {'id': 'TXN124', 'description': 'TIEN NHA THANG 4', 'amount': 2000000}
        ]

class MockSheetsClient:
    def get_worksheet(self, index=0):
        return self
    def get_all_records(self):
        return [
            {'Content': 'DONHANG001', 'Status': 'Pending', 'Paid At': ''},
            {'Content': 'DONHANG002', 'Status': 'Pending', 'Paid At': ''}
        ]
    def row_values(self, row):
        return ['Content', 'Status', 'Paid At']
    def update_cell(self, row, col, val):
        try:
            print(f"[MOCK] Updated Row {row}, Col {col} to '{val}'")
        except UnicodeEncodeError:
            print(f"[MOCK] Updated Row {row}, Col {col} to (Unicode Content)")

class MockNotifier:
    def send_message(self, text):
        print(f"[MOCK] Telegram Message Sent:\n{text}")

# Setup Logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(message)s')
logger = logging.getLogger("MockTest")

def simulate():
    logger.info("Initializing Simulation...")
    bank_api = MockBankAPI()
    sheets_client = MockSheetsClient()
    notifier = MockNotifier()
    processor = BankProcessor(sheets_client)
    
    # Simulating the main loop logic
    txns = bank_api.fetch_transactions()
    form_data = processor.get_form_data()
    
    for txn in txns:
        logger.info(f"Checking txn: {txn['description']}")
        matching_row, row_idx = processor.match_transaction(txn, form_data)
        
        if matching_row:
            logger.info(f"MATCH FOUND: {txn['id']} matches {matching_row['Content']}")
            if processor.mark_as_paid(row_idx):
                msg = f"Xac nhan: {txn['description']} thanh cong!"
                notifier.send_message(msg)
        else:
            logger.info(f"No match for: {txn['description']}")

if __name__ == "__main__":
    simulate()
