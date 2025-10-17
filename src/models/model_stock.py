"""
Description: Implements stock entity classes supporting trade recording and VWS price computation.
"""

from src.models.model_calculator import VWSPCalculator

class Stock(object):
    _trades = {}
    def __new__(cls, symbol, *args, **kwargs):
        if not hasattr(cls, '_instances'):
            cls._instances = {}
        symbol = symbol.upper()
        if not cls._instances.get(symbol, None):
            cls._instances[symbol] = super().__new__(cls)
        return cls._instances[symbol]

    def __init__(self, symbol):
            self._symbol = symbol
            self._lastDividend = 0.00
            self._parValue = 0.00
            self._vwsPrice = 0.00

    @property
    def symbol(self):
        return self._symbol

    @property
    def lastDividend(self):
        return self._lastDividend

    @lastDividend.setter
    def lastDividend(self, ld):
        if ld < 0.00:
            raise ValueError('LD must be greater than 0.00')
        self._lastDividend = ld

    @property
    def parValue(self):
        return self._parValue

    @parValue.setter
    def parValue(self, p):
        if p < 0.00:
            raise ValueError('Par Value must be greater than 0.00')
        self._parValue = p

    @property
    def vwsPrice(self):
        return self._vwsPrice

    @vwsPrice.setter
    def vwsPrice(self, p):
        self._vwsPrice = p

    def __repr__(self):
        return f"<Stock {self._symbol}>"

    @classmethod
    def getAllTrades(cls, symbol):
        return cls._trades.get(symbol)

    @classmethod
    def addNewTrade(cls, symbol, trade):
        if not cls._trades.get(symbol, []):
            cls._trades[symbol] = [trade]
        cls._trades[symbol].append(trade)

    # Not Required
    # @classmethod
    # def latestStockPrice(cls):
    #     cls._trades[-1].price

    @classmethod
    def getVWSPrice(cls, symbol):
        vwspCalc = VWSPCalculator(cls.getAllTrades(symbol))
        vwsPrice = vwspCalc.calculate()
        return vwsPrice

class CommonStock(Stock):

    def __init__(self, symbol):
        super().__init__(symbol)

    @property
    def Type(self):
        return 'COMMON'

class PreferredStock(Stock):

    def __init__(self, symbol):
        super().__init__(symbol)
        self._fixedDividend = 0.00

    @property
    def Type(self):
        return 'PREFERRED'

    @property
    def fixedDividend(self):
        return self._fixedDividend

    @fixedDividend.setter
    def fixedDividend(self, fd):
        if fd < 0.00:
            raise ValueError('Fixed Dividend must be greater than 0.00')
        self._fixedDividend = fd
