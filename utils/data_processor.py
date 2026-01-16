import re

def parse_transactions(raw_lines):
    """
    Parses raw lines into clean list of dictionaries
    Handles commas in ProductName and numbers
    """
    transactions = []
    
    for line in raw_lines:
        # Split by pipe |
        fields = line.split('|')
        if len(fields) < 8:  # Skip incorrect fields
            continue
            
        # Clean fields
        trans_id = fields[0].strip()
        date = fields[1].strip()
        prod_id = fields[2].strip()
        prod_name = re.sub(r',', ' ', fields[3].strip())  # "Mouse, Wireless" → "Mouse Wireless"
        qty_str = re.sub(r',', '', fields[4].strip())    # "1,500" → "1500"
        unit_str = re.sub(r',', '', fields[5].strip())
        cust_id = fields[6].strip()
        region = fields[7].strip()
        
        # Convert numbers
        try:
            quantity = int(qty_str)
            unit_price = float(unit_str)
        except:
            continue  # Skip invalid numbers
            
        transaction = {
            'TransactionID': trans_id,
            'Date': date,
            'ProductID': prod_id,
            'ProductName': prod_name,
            'Quantity': quantity,  # int
            'UnitPrice': unit_price,  # float
            'CustomerID': cust_id,
            'Region': region
        }
        transactions.append(transaction)
    
    return transactions

def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    """
    Validates transactions and applies optional filters
    Returns: (valid_transactions, invalid_count, filter_summary)
    """
    valid_transactions = []
    invalid_count = 0
    
    # Print available regions
    regions = set(t['Region'] for t in transactions)
    print("Available regions:", ', '.join(regions))
    
    # Print amount range
    amounts = [t['Quantity'] * t['UnitPrice'] for t in transactions]
    print(f"Transaction amount range: {min(amounts):.2f} - {max(amounts):.2f}")
    
    for t in transactions:
        amount = t['Quantity'] * t['UnitPrice']
        
        # VALIDATION - skip invalid
        if (t['Quantity'] <= 0 or t['UnitPrice'] <= 0 or
            not t['TransactionID'].startswith('T') or
            not t['ProductID'].startswith('P') or
            not t['CustomerID'].startswith('C') or
            not t['Region']):
            invalid_count += 1
            continue
        
        # FILTERS
        if region and t['Region'] != region:
            continue
        if min_amount and amount < min_amount:
            continue
        if max_amount and amount > max_amount:
            continue
            
        valid_transactions.append(t)
    
    # Summary
    filter_summary = {
        'total_input': len(transactions),
        'invalid': invalid_count,
        'filtered_by_region': len(transactions) - len(valid_transactions) if region else 0,
        'filtered_by_amount': 0,  # Simplified
        'final_count': len(valid_transactions)
    }
    
    print(f"After validation: {len(valid_transactions)} valid, {invalid_count} invalid")
    return valid_transactions, invalid_count, filter_summary
