"""
Description: Utility module providing helper functions for trade booking, trade loading and financial metric calculations services
"""

import json
import logging
import string
from datetime import datetime, timezone
import random
import pandas as pd
from src.config.config_file import TRADES_FILE

logger = logging.getLogger('logger')

def recordCalcResults(results_df, priceable, calcName, result, error_message):
    if results_df is None or not isinstance(results_df, pd.DataFrame):
        results_df = pd.DataFrame(columns=['stock_symbol', 'calculator_name', 'result', 'status', 'error_message'])
    stock_symbol = 'AllStockIndex'
    if calcName != 'GBCEIndex':
        stock_symbol = priceable.symbol
    df = pd.DataFrame([{'stock_symbol': stock_symbol,
                        'calculator_name': calcName,
                        'result': result,
                        'status': 'SUCCESS' if not error_message else 'FAILED',
                        'error_message': error_message if error_message else ''}])
    return pd.concat([results_df, df], ignore_index=True)

def loadTradeFile():
    file_path = TRADES_FILE
    try:
        with open(file_path, 'r') as json_file:
            data = json.load(json_file)
    except Exception as e:
        if isinstance(e, FileNotFoundError):
            logger.error('Unable to read trade data file, execution stops!!!')
            raise e
        raise e
    return data

def base36encode(number):
    alphabet = string.digits + string.ascii_uppercase
    base36 = ''
    while number:
        number, i = divmod(number, 36)
        base36 = alphabet[i] + base36
    return base36 or alphabet[0]

def generateTradeUID(stockSymbol, utcTimeStamp):
    dt = datetime.strptime(utcTimeStamp, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
    base36_encoded_epoch = base36encode(int(dt.timestamp()))
    rand = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f'{stockSymbol}-{base36_encoded_epoch}-{rand}'

