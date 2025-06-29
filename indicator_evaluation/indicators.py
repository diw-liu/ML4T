# This code is illustrative only.  It demonstrates that if one thinks
# of Indicators as a class, then you should have exactly five
# public indicators.
#
# Rules:
#  1. There must be exactly 5 public indicators
#  2. You may have unlimited private methods and private indicators
#  3. Public indicators must return single results vectors
#  4. NO PLOTTING anOR CHARTING from within the Indicators class.
#  5. Code external to the Indicators class can only call the 5 public indicators.
#  6. You may invoke the Public indicators with one argument set alone
#     However, indicators can have as many parameters as you want. What this means is
#     if you call SMA(30, startDate, endDate),
#     you cannot also call SMA(15, startDate, EndDate), when we get to P8. If this is
#     is your intent, then you need to makae a custom indicator:
#     like mySMA(30,15, StartDate, EndDate), and mySMA() can call SMA as many
#     times as desired.
#  7. Private methods can be invoked multiple times and with different arguments.
#  8. You can change the values of your arguments in P8. They do not need to match
#     what is used in P6.
#
# You are not required to implement Indicators as a class.
#

class Indicators:
    def __init__(self, dataframe):
        self.dataframe = dataframe

    # Public Inidator 1
    def GoldenCross(self, shortRange, longRange):
        sma_short = self._sma(shortRange)
        sma_long = self._sma(longRange)
        next_short = sma_short.shift(1)
        next_long = sma_long.shift(1)
        golden = 1 if (sma_short < sma_long) & (next_short > next_long) else 0
        death = -1 if (sma_short > sma_long) & (next_short < next_long) else 0
        return golden + death

    # # Public Indicator 2
    # def ind2(self):
    #     # Public method ind2
    #     # Implement your logic here
    #     pass
    #
    # # Public Indicator 3
    # def ind3(self):
    #     # Public method ind3
    #     # Implement your logic here
    #     pass
    #
    # # Public Indicator 4
    # def ind4(self):
    #     # Public method ind4
    #     # Implement your logic here
    #     pass
    #
    # # Public Indicator 5
    # def ind5(self):
    #     # Public method ind5
    #     # Implement your logic here
    #     pass

    # Unlimited PRIVATE methods and indicators
    # These can only be called by methods and indicators in this class
    #
    def _sma(self, days):
        sma = self.dataframe.rolling(window=days).mean()
        return sma.ffill().bfill()

    # def _private_method2(self):
    #     # Private method 2
    #     # Implement any helper functions/indicators or logic here
    #     pass
    #
    # def _private_method3(self):
    #     # Private method 3
    #     # Implement any helper functions/indicators or logic here
    #     pass

    # and so on....