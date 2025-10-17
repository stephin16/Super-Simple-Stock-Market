"""
Description: Handles metric computation for trades and stocks through the calculator framework.
"""

import datetime
from src.models.model_calculator import CalculatorFactory
from src.services.trade_loader_service import loadTradesInMemory


def computeMeterics(metericToRun='DividendYield', *args):
    calculatorFactory = CalculatorFactory()
    calculator = calculatorFactory.get_calculator(metericToRun, args[0])
    try:
        if args:
            return calculator.calculate(args[1])
        else:
            return calculator.calculate()
    except Exception as e:
        raise e
