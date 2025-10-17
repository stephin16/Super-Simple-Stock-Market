"""
Description: Entry-point service managing trade execution and analytical metric workflows.
"""

import datetime
import logging
import math
from src.services.trade_loader_service import loadTradesInMemory
from src.services.trade_booking_service import executeBooking
from src.services.compute_meterics_service import computeMeterics
from src.services.utils.services_utility import recordCalcResults

logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.DEBUG,  # or INFO
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

def getSampleTradesToRun():
    ## For the sake of simplicity defining the time range of 5 mins. for getting the scope of trades to be valued
    kwargs = {'initTimeStamp': datetime.datetime(2025, 10, 17, 2, 26, 39, tzinfo=datetime.timezone.utc),
              'finalTimeStamp': datetime.datetime(2025, 10, 17, 2, 31, 39, tzinfo=datetime.timezone.utc)}
    stockObjs = loadTradesInMemory(**kwargs)
    return list(stockObjs)

def runService(action = 'BookSingleTrade'):
    """
       Execute a trading workflow or perform analytical metrics calculations.

       This function acts as a high-level service controller that either:
       - Books a single trade when `action` is `'BookSingleTrade'`.
       - Executes a series of analytical computations when `action` is `'Run Meterics'`.

       When executing metrics, the function performs the following operations:
           1. **Dividend Yield (DY)** — using a sample price of 96.00.
           2. **Price-to-Earnings Ratio (PERatio)** — using the same sample price.
           3. **Volume Weighted Stock Price (VWSPrice)** — for each stock in the sample set.
           4. **GBCE All Share Index** — computed as the geometric mean of all VWS prices.

       Results and any calculation errors are logged and recorded in a
       cumulative results DataFrame.
    """

    if action == 'BookSingleTrade':
        executeBooking()
    elif action == 'Run Meterics':
        stocks = getSampleTradesToRun()
        results_df = None

        ## 1. Calculate DY
        args = [stocks[0], 96.00]  ### Price = 96.00 taking as sample input to DY, PE Ratio
        errorMsg = ''
        try:
            results = computeMeterics(metericToRun='DividendYield', *args)
        except Exception as e:
            errorMsg = f'Error while executing calc.: {e}'
            logger.error(errorMsg)
        results_df = recordCalcResults(results_df, stocks[0], 'DividendYield', results, errorMsg)

        ## 2. Calculate PE Ratio
        errorMsg = ''
        try:
            results = computeMeterics(metericToRun='PERatio', *args)
        except Exception as e:
            errorMsg = f'Error while executing calc.: {e}'
            logger.error(errorMsg)
        results_df = recordCalcResults(results_df, stocks[0], 'PERatio', results, errorMsg)

        ## 3. Calculate VWSPrice
        vwsPriceResults = []
        for stock in stocks:
            errorMsg = ''
            try:
                symbol = stock.symbol
                results = stock.getVWSPrice(symbol)
                vwsPriceResults.append(results)
            except Exception as e:
                errorMsg = f'Error while executing calc.: {e}'
                logger.error(errorMsg)
            results_df = recordCalcResults(results_df, stock, 'VWSPrice', results, errorMsg)

        ## 4. Calculate GBCE All Share Index from VWSPriceResults
        try:
            res = 1
            for price in vwsPriceResults:
                res = res * price
            results = math.pow(res,1/len(vwsPriceResults))
        except Exception as e:
            errorMsg = f'Error while executing calc.: {e}'
            logger.error(errorMsg)
        results_df = recordCalcResults(results_df, stocks, 'GBCEIndex', results, errorMsg)
        logger.info(f'Results after executing {action}:')
        logger.info(str(results_df))

def main():
    ## TODO: Make your changes here for testing the functionality
    ## Run Meterics -> for getting results of Stock meterics: DY, PERatio, VWSP, GCBEIndex
    ## BookSingleTrade -> for booking a single trade
    runService(action = 'BookSingleTrade')

if __name__ == '__main__':
    main()

