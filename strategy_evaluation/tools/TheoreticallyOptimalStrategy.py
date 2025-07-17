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
    prices = get_data(symbols, pd.date_range(sd, ed))[symbols]
    price_series = prices[symbol]
    price_diff = price_series.shift(-1) - price_series

    target_position = pd.Series(0, index=price_series.index)
    target_position[price_diff > 0] = 1000
    target_position[price_diff < 0] = -1000

    prev_position = target_position.shift(1).fillna(0).astype(int)
    shares = (target_position - prev_position).abs()

    trade_dates = prices.index[shares != 0]
    orders = ["BUY" if tp > 0 else "SELL" for tp in target_position[shares != 0]]

    res = pd.DataFrame({
        'Date': trade_dates,
        'Symbol': symbol,
        'Order': orders,
        'Shares': shares[shares != 0].astype(int)
    })
    res.set_index('Date', inplace=True)
    return res