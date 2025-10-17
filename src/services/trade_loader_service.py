"""
Description:
Loads trade records from file, rebuilds Trade and Stock entities, and prepares
in-memory data structures for downstream calculations.
"""
import logging
from src.services.utils.services_utility import loadTradeFile, generateTradeUID
from src.models.model_stock import PreferredStock, CommonStock
from src.models.model_trade import Trade
from datetime import datetime, timezone

logger = logging.getLogger(__name__)

def loadTradesInMemory(**kwargs):
    """Loads trade records from file and constructs corresponding in-memory stock and trade objects."""

    stockObjects = set()
    data = loadTradeFile()
    for trade in data:
        if kwargs and not (kwargs['initTimeStamp']<=datetime.strptime(trade['timestamp'], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)<=kwargs['finalTimeStamp']):
            logger.info('Trade does not fall into the expected time range, so not loaded')
            continue

        stock = trade['stock']
        tradeUID = generateTradeUID(stock['symbol'], trade['timestamp'])
        ## Building the tradeObject
        tradeObj = Trade(tradeUID, trade['timestamp'])
        tradeObj.indicator = trade['indicator']
        tradeObj.quantity = trade['quantity']
        tradeObj.price = trade['price']
        ## Building the Stock Object
        stockObj = CommonStock(stock['symbol']) if stock['type'] == 'COMMON' else PreferredStock(stock['symbol'])
        stockObj.lastDividend = stock['last_dividend']
        stockObj.parValue = stock['par_value']
        if stock['type'] == 'PREFERRED':
            stockObj.fixedDividend = stock['fixed_dividend']
        stockObj.addNewTrade(stock['symbol'], tradeObj)
        stockObjects.add(stockObj)
    return stockObjects

def main():
    stockObjects = loadTradesInMemory()
    logger.debug(f'Stock Objects:{stockObjects}, len:{len(stockObjects)}')
    for stockObj in stockObjects:
        symbol = stockObj.symbol
        logger.debug(f'Active Trades for Stock:{stockObj}:{stockObj.getAllTrades(symbol)}')

if __name__ == '__main__':
    main()











