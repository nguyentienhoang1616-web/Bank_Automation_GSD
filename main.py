import time
import os
import logging
from dotenv import load_dotenv

from clients.bank_api import BankAPIClient
from clients.sheets_api import SheetsClient
from clients.notifier import TelegramNotifier
from processor import BankProcessor

# Configuration
load_dotenv()
LOG_LEVEL = logging.INFO
POLL_INTERVAL = 60 * 5  # 5 minutes
PROCESSED_FILE = "processed_txns.txt"

# Setup Logging
logging.basicConfig(
    level=LOG_LEVEL,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("BankAutomation")

def load_processed_txns():
    if not os.path.exists(PROCESSED_FILE):
        return set()
    with open(PROCESSED_FILE, 'r') as f:
        return set(line.strip() for line in f)

def save_processed_txn(txn_id):
    with open(PROCESSED_FILE, 'a') as f:
        f.write(f"{txn_id}\n")

def main():
    logger.info("Starting Bank Automation Tool...")
    
    # Initialize Clients
    bank_api = BankAPIClient(os.getenv("CASSO_API_KEY"))
    sheets_client = SheetsClient(
        os.getenv("GOOGLE_SERVICE_ACCOUNT_FILE"),
        os.getenv("GOOGLE_SHEET_ID")
    )
    notifier = TelegramNotifier(
        os.getenv("TELEGRAM_BOT_TOKEN"),
        os.getenv("TELEGRAM_CHAT_ID")
    )
    processor = BankProcessor(sheets_client)
    
    processed_txns = load_processed_txns()
    
    while True:
        try:
            logger.info("Checking for new transactions...")
            
            # 1. Fetch transactions
            txns = bank_api.fetch_transactions(limit=20)
            if not txns:
                logger.info("No transactions found or error occurred.")
            
            # 2. Fetch form data
            form_data = processor.get_form_data()
            if not form_data:
                logger.warning("Could not retrieve form data from Google Sheets.")
            
            # 3. Process each transaction
            for txn in txns:
                txn_id = str(txn.get('id') or txn.get('tid'))
                
                if txn_id in processed_txns:
                    continue
                
                logger.info(f"Processing new txn: {txn_id} - {txn.get('description')}")
                
                matching_row, row_idx = processor.match_transaction(txn, form_data)
                
                if matching_row:
                    logger.info(f"Match found for txn {txn_id} at row {row_idx}!")
                    
                    # Update status in Google Sheets
                    if processor.mark_as_paid(row_idx):
                        logger.info(f"Updated row {row_idx} to 'Đã thanh toán'.")
                        
                        # Send Notification
                        msg = (
                            f"✅ <b>Xác nhận chuyển khoản thành công!</b>\n\n"
                            f"Nội dung: {txn.get('description')}\n"
                            f"Số tiền: {txn.get('amount'):,}đ\n"
                            f"Cảm ơn bạn đã chuyển khoản thành công!"
                        )
                        notifier.send_message(msg)
                    else:
                        logger.error(f"Failed to update Google Sheets for txn {txn_id}.")
                
                # Mark as processed regardless of match (to avoid re-checking non-matching old txns)
                # Or only mark if matched? Usually safer to mark all seen txns.
                processed_txns.add(txn_id)
                save_processed_txn(txn_id)

        except Exception as e:
            logger.error(f"An unexpected error occurred in the loop: {e}", exc_info=True)
        
        logger.info(f"Sleeping for {POLL_INTERVAL} seconds...")
        time.sleep(POLL_INTERVAL)

if __name__ == "__main__":
    main()
