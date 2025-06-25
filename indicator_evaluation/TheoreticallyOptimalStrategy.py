import datetime as dt
import pandas as pd
from util import get_data

def author():
    return "dliu449"

def study_group():
    return "dliu449"

def testPolicy(symbol="AAPL", sd=dt.datetime(2010, 1, 1), ed=dt.datetime(2011,12,31), sv = 100000):
    # Code implementing a TheoreticallyOptimalStrategy. It should implement testPolicy(), which returns a trades Pandas.DataFrame
    #
    # Parameters
    #     symbol    - the stock symbol to act on
    #     sd        - A DateTime object that represents the start date
    #     ed        - A DateTime object that represents the end date
    #     sv        - Start value of the portfolio
    #
    # Returns
    #     A single column data frame, indexed by date, whose values represent trades for each trading day
    #    (from the start date to the end date of a given period). Legal values are +1000.0 indicating a BUY
    #    of 1000 shares, -1000.0 indicating a SELL of 1000 shares, and 0.0 indicating NOTHING. Values of +2000
    #    and -2000 for trades are also legal so long as net holdings are constrained to -1000, 0, and 1000.
    #    Note: The format of this data frame differs from the one developed in a prior project.
    #
    # Return Type
    #     pandas.DataFrame
    symbols = [symbol]
    print(symbols)
    prices = get_data(symbols, pd.date_range(sd, ed))[symbols]
    print(prices)
    res = pd.DataFrame(0, index=prices.index, columns=symbols)
    for i in range(len(prices)-1):
        current_price = prices.iloc[i][symbol]
        next_price = prices.iloc[i + 1][symbol]
        if next_price > current_price:
            target_position = 1000  # Go long
        elif next_price < current_price:
            target_position = -1000  # Go short
        else:
            target_position = 0  # Stay neutral
    print(res)
    print(prices)

if __name__ == "__main__":
    testPolicy(symbol="AAPL", sd=dt.datetime(2010, 1, 1), ed=dt.datetime(2011,12,31), sv = 100000)
