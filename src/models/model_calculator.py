"""
Description: Defines calculator classes for computing key financial metrics such as Dividend Yield, P/E Ratio, and Volume Weighted Stock Price (VWSP).
"""
import logging
import math

from src.models.model_trade import Trade

logger = logging.getLogger(__name__)

class SinglePriceableCalculator(object):
    """Base calculator for operations on a single priceable instrument (e.g., a stock)."""

    def __init__(self, priceable):
        self._priceable = priceable
        self._calcName = self.__class__.__name__

    @property
    def calcName(self):
        return self._calcName

    @calcName.setter
    def calcName(self, name):
        self._calcName = name

    @property
    def priceable(self):
        return self._priceable

    def calculate(self, *args, **kwargs):
        pass

class MultiPriceableCalculator(object):
    """Base calculator for computations involving multiple priceable instruments (e.g., trades)."""

    def __init__(self, priceables):
        self._priceables = priceables
        self._calcName = self.__class__.__name__

    @property
    def calcName(self):
        return self._calcName

    @calcName.setter
    def calcName(self, name):
        self._calcName = name

    @property
    def priceables(self):
        return self._priceables

    def calculate(self, *args, **kwargs):
        pass


class DividendYieldCalculator(SinglePriceableCalculator):
    """Calculates the Dividend Yield for a given stock based on its dividend and price."""

    def __init__(self, priceable):
        super().__init__(priceable)

    def calculate(self, price):
        if self.priceable.Type == 'COMMON':
            return self.priceable.lastDividend / price
        elif self.priceable.Type == 'PREFERRED':
            return self.priceable.fixedDividend / price
        else:
            raise Exception (f'{self.calcName} does not support this type of priceable')

class PERatioCalculator(SinglePriceableCalculator):
    """Calculates the Price-to-Earnings (P/E) Ratio for a given stock."""
    def __init__(self, priceable):
        super().__init__(priceable)

    def calculate(self, price):
        if self.priceable.lastDividend == 0.00:
            raise Exception(f'The last dividend is 0.00 for this stock:{self.priceable.symbol}')
        return self.priceable.lastDividend / price

class VWSPCalculator(MultiPriceableCalculator):
    """Computes the Volume Weighted Stock Price on the basis of last 5 min. trading activity"""

    def __init__(self, priceables):
        super().__init__(priceables)

    def calculate(self):
        ttlQuantity = 0.00
        ttlPrice = 0.00
        if not all([isinstance(priceable, Trade) for priceable in self.priceables]):
            raise TypeError('Priceables must be of type Trade')
        for priceable in self.priceables:
            ttlQuantity += priceable.quantity
            ttlPrice += priceable.price * priceable.quantity
        return ttlPrice/ttlQuantity

class CalculatorFactory(object):
    """Factory class for handling calculator instances based on the specified metric type."""

    @staticmethod
    def get_calculator(calc_type, priceables):
        if calc_type == 'DividendYield':
            if isinstance(priceables, list):
                priceables = priceables[0]
            return DividendYieldCalculator(priceables)
        elif calc_type == 'PERatio':
            if isinstance(priceables, list):
                priceables = priceables[0]
            return PERatioCalculator(priceables)
        elif calc_type == 'VWSP':
            return VWSPCalculator(priceables)