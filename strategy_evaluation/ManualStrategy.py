import datetime as dt
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from tools.indicators import Indicators

from util import get_data

def generate_signal(prices, signals, sd, ed):
    start_date_str = sd.strftime("%Y-%m-%d")
    end_date_str = ed.strftime("%Y-%m-%d")

    name = f'Signal Graph {start_date_str} to {end_date_str}'

    plt.figure(figsize=(12, 6))
    plt.plot(prices['Close'], color='dimgray', linewidth=2, label='Close Price')

    buy_signals = signals[signals == 1].index
    sell_signals = signals[signals == -1].index

    plt.scatter(buy_signals, prices.loc[buy_signals, 'Close'],
                color='limegreen', marker='^', s=80,
                label='Buy Signal', zorder=3)

    plt.scatter(sell_signals, prices.loc[sell_signals, 'Close'],
                color='red', marker='v', s=80,
                label='Sell Signal', zorder=3)

    plt.title(name)
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend(loc='lower left')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.axhline(1.0, color='gray', linestyle=':', alpha=0.5)
    plt.tight_layout()
    plt.savefig(f"images/{name}.png", dpi=300)
    plt.show()

class ManualStrategy():

    def init(self, verbose=False, impact=0.0, commission=0.0):
        self.verbose = verbose
        self.impact = impact
        self.commission = commission

    def author(self):
        return "dliu449"

    def study_group(self):
        return "dliu449"

    def add_evidence(
        self,
        symbol='IBM',
        sd=dt.datetime(2008, 1, 1, 0, 0),
        ed=dt.datetime(2009, 1, 1, 0, 0),
        sv=100000
    ):
        pass

    def testPolicy(
        self,
        symbol='IBM',
        sd=dt.datetime(2009, 1, 1, 0, 0),
        ed=dt.datetime(2010, 1, 1, 0, 0),
        sv=100000
    ):
        prices = self.get_adjusted_prices(symbol, sd, ed)
        signals = self.get_signal(prices)

        generate_signal(prices, signals, sd, ed)

        target_position = pd.Series(0, index=prices.index)
        target_position[signals > 0] = 1000
        target_position[signals < 0] = -1000
        target_position[0] = 1000
        target_position = target_position.replace(0, np.nan).ffill()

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

        last_price_date = prices.index[-1]

        if last_price_date not in res.index:
            new_row = pd.DataFrame({
                'Symbol': [symbol],
                'Order': ['BUY'],  # Or 'SELL' depending on use case
                'Shares': [0]
            }, index=[last_price_date])

            res = pd.concat([res, new_row])

        return res

    def get_signal(self, dataframe):
        indicator = Indicators(dataframe)

        # Compute indicators
        golden_cross_signal = indicator.GoldenCross(5, 30).replace(0, np.nan).ffill().fillna(0)
        bollinger_band_signals = indicator.BollingerBands(50).fillna(0)
        cci_signals = indicator.CCI(20).fillna(0)
        nine_signals = indicator.NineCount().fillna(0)
        stoch_signals = indicator.Stochastic().fillna(0)

        # 1. Create boolean Series for conditions
        bull_signals = (golden_cross_signal > 0).astype(int)
        bear_signals = (golden_cross_signal < 0).astype(int)

        # 2. Use BITWISE operators with proper parentheses
        oversold = (
            ((bollinger_band_signals < -1.0) & (cci_signals < -100)) |
            ((cci_signals < -100) & (stoch_signals < 20)) |
            ((bollinger_band_signals < -1.0) & (stoch_signals < 20))
        )

        overbought = (
            ((bollinger_band_signals > 1.0) & (cci_signals > 100)) |
            ((cci_signals > 100) & (stoch_signals > 80)) |
            ((bollinger_band_signals > 1.0) & (stoch_signals > 80))
        )

        # 3. Extreme sentiment
        extreme_bull = (nine_signals >= 8)
        extreme_bear = (nine_signals <= -8)

        # 4. Combine conditions with BITWISE operators
        long_condition = bear_signals & (oversold | extreme_bear)
        short_condition = bull_signals & (overbought | extreme_bull)

        # 5. Initialize result with zeros
        res = pd.Series(0, index=dataframe.index)

        # 6. Assign positions using boolean indexing
        res.loc[long_condition] = 1  # LONG position
        res.loc[short_condition] = -1  # SHORT position

        return res

    def get_adjusted_prices(self, symbol, sd, ed):
        raw_close = get_data([symbol], pd.date_range(sd, ed), colname='Close')[symbol]
        raw_high = get_data([symbol], pd.date_range(sd, ed), colname='High')[symbol]
        raw_low = get_data([symbol], pd.date_range(sd, ed), colname='Low')[symbol]
        adj_close = get_data([symbol], pd.date_range(sd, ed))[symbol]

        ratio = adj_close / raw_close
        ratio = ratio.fillna(1.0)

        adj_high = raw_high * ratio
        adj_low = raw_low * ratio

        return pd.DataFrame({
            'Close': adj_close,
            'High': adj_high,
            'Low': adj_low
        }, index=raw_close.index)