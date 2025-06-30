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
import pandas as pd

class Indicators:
    def __init__(self, dataframe):
        self.dataframe = dataframe

    def _sma(self, days):
        return self.dataframe['Close'].rolling(window=days, min_periods=days).mean().squeeze()

    def _std(self,days):
        return self.dataframe['Close'].rolling(window=days, min_periods=days).std().squeeze()

    # Public Inidator 1
    def GoldenCross(self, shortRange, longRange):
        sma_short = self._sma(shortRange)
        sma_long = self._sma(longRange)

        # Create previous day's SMAs for crossover detection
        prev_short = sma_short.shift(1)
        prev_long = sma_long.shift(1)

        # Use crossover logic
        golden = (prev_short < prev_long) & (sma_short > sma_long)
        death = (prev_short > prev_long) & (sma_short < sma_long)

        # Create a full-size signal series (to match original dataframe index)
        signal = pd.Series(0, index=self.dataframe.index)
        signal[golden] = 1
        signal[death] = -1
        return signal

    # Public Indicator 2
    def BollingerBands(self, days):
        sma = self._sma(days)
        std = self._std(days)
        prices = self.dataframe['Close']

        upper = sma + 2 * std
        lower = sma - 2 * std

        percent_b = (prices - lower) / (upper - lower)
        return percent_b

    # Public Indicator 3
    def CCI(self, days):
        df = self.dataframe
        tp = (df['High'] + df['Low'] + df['Close']) / 3
        sma = tp.rolling(window=days).mean()
        mad = tp.rolling(window=days).apply(lambda x: pd.Series(x).mad(), raw=False)

        cci = (tp - sma) / (0.015 * mad)
        return cci

    # # Public Indicator 4
    def NineCount(self):
        prices = self.dataframe['Close']
        count = 0
        result = []

        for i in range(len(prices)):
            if i < 4:
                result.append(0)
                continue

            curr_close = prices[i]
            prior_close = prices[i - 4]

            if curr_close > prior_close:
                count = count + 1 if count >= 0 else 1
            elif curr_close < prior_close:
                count = count - 1 if count <= 0 else -1
            else:
                count = 0  # reset on tie

            # Cap count at ±9
            if abs(count) > 9:
                count = 0

            result.append(count)
        result_series = pd.Series(result, index=prices.index)
        signals = pd.Series(0, index=prices.index)
        signals[result_series == 9] = 1
        signals[result_series == -9] = -1
        return signals

    def Stochastic(self, k_period=14, d_period=3):
        df = self.dataframe
        low_min = df['Low'].rolling(window=k_period).min()
        high_max = df['High'].rolling(window=k_period).max()
        percent_k = 100 * ((df['Close'] - low_min) / (high_max - low_min))
        percent_d = percent_k.rolling(window=d_period).mean()

        # Shift for crossover detection
        prev_k = percent_k.shift(1)
        prev_d = percent_d.shift(1)

        # Buy signal: %K crosses above %D and is below 20
        buy = (prev_k < prev_d) & (percent_k > percent_d) & (percent_k < 20)

        # Sell signal: %K crosses below %D and is above 80
        sell = (prev_k > prev_d) & (percent_k < percent_d) & (percent_k > 80)

        # Create signal series
        signal = pd.Series(0, index=df.index)
        signal[buy] = 1
        signal[sell] = -1

        return signal

    # # Public Indicator 5
    # def ind5(self):
    #     # Public method ind5
    #     # Implement your logic here
    #     pass

    # Unlimited PRIVATE methods and indicators
    # These can only be called by methods and indicators in this class
    #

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