from utils.file_handler import read_sales_data
from utils.data_processor import parse_transactions, validate_and_filter

# Test
raw_lines = read_sales_data('data/sales_data.txt')
print(f"Raw lines: {len(raw_lines)}")

transactions = parse_transactions(raw_lines)
print(f"Parsed transactions: {len(transactions)}")

valid, invalid, summary = validate_and_filter(transactions)
print("Summary:", summary)
