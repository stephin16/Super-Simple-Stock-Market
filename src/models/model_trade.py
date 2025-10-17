"""
Description: Implements the Trade entity encapsulating transaction metadata and validation logic.
"""

class Trade(object):
    def __init__(self, uniqueTrdId, timestamp):
        self._uniqueTrdId = uniqueTrdId
        self._timestamp = timestamp
        self._indicator = ''
        self._quantity = 0
        self._price = 0.00

    @property
    def uniqueTrdId(self):
        return self._uniqueTrdId

    @property
    def timestamp(self):
        return self._timestamp

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, q):
        if q<0:
            raise ValueError('Quantity cannot be negative')
        self._quantity = q

    @property
    def indicator(self):
        return self._indicator

    @indicator.setter
    def indicator(self, value):
        self._indicator = value

    @property
    def price(self):
        return self._price

    ## This is assumed current price at which the sale has happend have taken it for the convinience of
    @price.setter
    def price(self, p):
        if p<0:
            raise ValueError('Price cannot be negative')
        self._price = p

    def __repr__(self):
        return f'Trade <{self.uniqueTrdId}>'

