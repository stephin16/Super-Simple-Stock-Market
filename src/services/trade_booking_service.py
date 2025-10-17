
"""
Description:
Utility file that simulates a trade booking system by generating, validating,
and persisting dummy trade data. It supports randomized trade creation,
field-level validation, and JSON-based storage for development and testing.
"""

import json
import logging
import random
import datetime
import time
from src.config.config_file import TRADES_FILE

logger = logging.getLogger(__name__)

def get_current_timestamp():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def createDummyTrade(*args):
    logger.info('Creating dummy trade')
    stocks = [
        {'symbol': 'TEA', 'type': 'COMMON', 'last_dividend': 0, 'fixed_dividend': None, 'par_value': 100},
        {'symbol': 'POP', 'type': 'COMMON', 'last_dividend': 8, 'fixed_dividend': None, 'par_value': 100},
        {'symbol': 'ALE', 'type': 'COMMON', 'last_dividend': 23, 'fixed_dividend': None, 'par_value': 60},
        {'symbol': 'GIN', 'type': 'PREFERRED', 'last_dividend': 8, 'fixed_dividend': 0.02, 'par_value': 100},
        {'symbol': 'JOE', 'type': 'COMMON', 'last_dividend': 13, 'fixed_dividend': None, 'par_value': 250}
    ]

    stock = random.choice(stocks) if not args[0] else stocks[args[1]]
    trade = {
        'timestamp': get_current_timestamp(),
        'stock': stock,
        'quantity': random.randint(10, 500),
        'indicator': random.choice(['BUY', 'SELL']),
        'price': round(random.uniform(50.0, 150.0), 2)
    }
    logger.info('Dummy Trade Created:')
    logger.info(trade)

    return trade

def tradeValidation(trade):
    logger.info('Starting trade validations')
    # Step-1 Checking if required top-level fields present
    logger.info('Validating top-level fields')
    required_fields = ['timestamp', 'stock', 'quantity', 'indicator', 'price']
    for field in required_fields:
        if field not in trade:
            raise ValueError(f"Missing required field: '{field}'")

    # Step-2 Validating timestamp
    logger.info('Validating timestamp of the trades')
    ts = trade['timestamp']
    if not isinstance(ts, str):
        raise ValueError('timestamp must be a string')

    # Step-3 Validating stock object fields
    logger.info('Validating top-level stock object fields')
    stock = trade['stock']
    if not isinstance(stock, dict):
        raise ValueError('stock must be a dictionary')

    required_stock_fields = ['symbol', 'type', 'last_dividend', 'fixed_dividend', 'par_value']
    for field in required_stock_fields:
        if field not in stock:
            raise ValueError(f"Missing stock field: '{field}'")

    # Step-4 Validating stock object values
    logger.info('Validating stock object values')
    if not isinstance(stock['symbol'], str) or not stock['symbol'].isalpha():
        raise ValueError('stock.symbol must be a string of letters')
    if stock['type'] not in ('COMMON', 'PREFERRED'):
        raise ValueError("stock.type must be either 'COMMON' or 'PREFERRED'")
    if not (isinstance(stock['last_dividend'], (int, float)) and stock['last_dividend'] >= 0):
        raise ValueError('stock.last_dividend must be >= 0')
    if stock['fixed_dividend'] is not None:
        if not (isinstance(stock['fixed_dividend'], (int, float)) and 0 <= stock['fixed_dividend'] <= 1):
            raise ValueError('stock.fixed_dividend must be None or between 0 and 1')
    if not (isinstance(stock['par_value'], (int, float)) and stock['par_value'] > 0):
        raise ValueError('stock.par_value must be > 0')

    # Step-5 Validating trade-level numeric fields
    logger.info('Validating trade-level numeric fields')
    if not (isinstance(trade['quantity'], int) and trade['quantity'] > 0):
        raise ValueError('quantity must be a positive integer')
    if trade['indicator'] not in ('BUY', 'SELL'):
        raise ValueError("indicator must be 'BUY' or 'SELL'")
    if not (isinstance(trade['price'], (int, float)) and trade['price'] > 0):
        raise ValueError('price must be > 0')

    logger.info('Trade validations completed, trade in good shape')
    return True

def bookTrade(trade):
    logger.info('Writing the new trade to DB in this case to the json file')
    file_path = TRADES_FILE
    try:
        with open(file_path, 'r') as json_file:
            data = json.load(json_file)
        data.append(trade)
        with open(file_path, 'w') as json_file:
            json.dump(data, json_file, indent=4)
        logger.info('New Trade Added Successfully')

    except Exception as e:
        logger.error(f'Error while loading or writing to json file: {e}')

def executeBooking(dryRun = False):
    if dryRun:  ### set this flag to False if want to create only one dummy trade
        i = 0
        while i <= 4:
            for _ in range(4):
                trade = createDummyTrade(dryRun, i)
                if tradeValidation(trade):
                    bookTrade(trade)
                else:
                    logger.error('Trade validations failed, not able to book new trade')
                time.sleep(5)
            i=i+1
    else:
        trade = createDummyTrade(dryRun)
        if tradeValidation(trade):
            bookTrade(trade)

def main():
    executeBooking(dryRun = True)

if __name__ == '__main__':
    main()