import TheoreticallyOptimalStrategy as tos
import marketsimcode as msc
from indicators import Indicators

import matplotlib.pyplot as plt
import pandas as pd
import datetime as dt
from util import get_data


def get_adjusted_prices(symbol, sd, ed):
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

def generate_goldenCross(prices, short, long, signals):
    title = 'Price and Moving Averages'
    short = short.dropna()
    long = long.dropna()

    plt.figure(figsize=(12, 6))
    plt.plot(prices['Close'], color='green', linewidth=2, label='Price')
    plt.plot(short, color='blue', linewidth=1.5, linestyle='--', label='Short SMA')
    plt.plot(long, color='red', linewidth=1.5, linestyle='-', label='Long SMA')

    signal_dates = signals[signals != 0].index
    for date in signal_dates:
        color = 'green' if signals.loc[date] == 1 else 'red'
        linestyle = '--' if signals.loc[date] == 1 else ':'
        plt.axvline(x=date, color=color, linestyle=linestyle, alpha=0.7)

    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Prices')

    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)

    plt.axhline(1.0, color='gray', linestyle=':', alpha=0.5)
    plt.tight_layout()

    plt.savefig(f"images/{title}.png", dpi=300)

    # plt.show()
    plt.clf()

def generate_bollingerBands(prices, days, std):
    title = 'Bollinger Bands'
    sma = days.dropna()
    std = std.dropna()

    upper_band = sma + (2 * std)
    lower_band = sma - (2 * std)

    plt.figure(figsize=(12, 6))
    plt.plot(prices['Close'], color='green', linewidth=2, label='Price')
    plt.plot(upper_band, color='blue', linewidth=1.5, linestyle='--', label='Upper Band (+2σ)')
    plt.plot(lower_band, color='red', linewidth=1.5, linestyle='-', label='Lower Band (−2σ)')
    plt.plot(sma, color='black', linewidth=1, label='SMA')

    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Prices')

    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.axhline(1.0, color='gray', linestyle=':', alpha=0.5)
    plt.tight_layout()

    plt.savefig(f"images/{title}.png", dpi=300)

    # plt.show()
    plt.clf()

def generate_bollingerBands_signals(signals):
    title = 'Bollinger Bands %B'

    plt.figure(figsize=(12, 6))
    plt.plot(signals, color='blue', linewidth=1.5, label='%B')

    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Bollinger Bands %B Value')
    plt.yticks([0.0, 0.5, 1.0])

    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.axhline(1.0, color='gray', linestyle=':', alpha=0.5)
    plt.axhline(0.5, color='gray', linestyle=':', alpha=0.5)
    plt.axhline(0.0, color='gray', linestyle=':', alpha=0.5)

    plt.tight_layout()
    plt.savefig(f"images/{title}.png", dpi=300)

    # plt.show()
    plt.clf()

def generate_CCI_signals(signals):
    title = 'CCI Indicator'

    plt.figure(figsize=(12, 6))
    plt.plot(signals, color='blue', linewidth=1.5, label='CCI ')

    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('CCI Value')
    plt.legend()

    plt.grid(True, linestyle='--', alpha=0.6)
    plt.axhline(100, color='gray', linestyle=':', alpha=0.5)
    plt.axhline(-100, color='gray', linestyle=':', alpha=0.5)
    plt.axhline(0, color='gray', linestyle=':', alpha=0.5)

    plt.tight_layout()
    plt.savefig(f"images/{title}.png", dpi=300)

    # plt.show()
    plt.clf()

def generate_NineCount_signals(prices, signals):
    title = 'NineCount'

    plt.figure(figsize=(12, 6))
    plt.plot(prices['Close'], color='green', linewidth=2, label='Price')

    sell_labeled = False
    buy_labeled = False
    signal_dates = signals[signals != 0].index
    for date in signal_dates:
        color = 'green' if signals.loc[date] == 1 else 'red'
        linestyle = '--' if signals.loc[date] == 1 else ':'

        if signals.loc[date] == 1 and not sell_labeled:
            label = 'Sell Signal (+9)'
            sell_labeled = True
        elif signals.loc[date] == -1 and not buy_labeled:
            label = 'Buy Signal (-9)'
            buy_labeled = True
        else:
            label = None

        plt.axvline(x=date, color=color, linestyle=linestyle, alpha=0.7, label = label)

    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Prices')

    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)

    plt.axhline(1.0, color='gray', linestyle=':', alpha=0.5)
    plt.tight_layout()

    plt.savefig(f"images/{title}.png", dpi=300)

    # plt.show()
    plt.clf()

def generate_Stochastic_signals(prices, signals):
    title = 'Stochastic'

    plt.figure(figsize=(12, 6))
    plt.plot(prices['Close'], color='green', linewidth=2, label='Price')

    sell_labeled = False
    buy_labeled = False
    signal_dates = signals[signals != 0].index
    for date in signal_dates:
        color = 'green' if signals.loc[date] == 1 else 'red'
        linestyle = '--' if signals.loc[date] == 1 else ':'

        if signals.loc[date] == 1 and not sell_labeled:
            label = 'Sell Signal'
            sell_labeled = True
        elif signals.loc[date] == -1 and not buy_labeled:
            label = 'Buy Signal'
            buy_labeled = True
        else:
            label = None

        plt.axvline(x=date, color=color, linestyle=linestyle, alpha=0.7, label = label)

    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Prices')

    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)

    plt.axhline(1.0, color='gray', linestyle=':', alpha=0.5)
    plt.tight_layout()

    plt.savefig(f"images/{title}.png", dpi=300)

    # plt.show()
    plt.clf()

def generate_plot(bench_norm, tos_norm):
    name = "Theoretically Optimal Strategy vs Benchmark"

    plt.figure(figsize=(12, 6))
    plt.plot(bench_norm, color='purple', label='Benchmark')
    plt.plot(tos_norm, color='red', label='Theoretically Optimal')
    plt.title(name)
    plt.xlabel('Date')
    plt.ylabel('Normalized Portfolio Value')
    plt.legend()
    plt.grid(True)
    plt.savefig(f"images/{name}.png", dpi=300)

    # plt.show()
    plt.clf()

def generate_metric(bench_norm, tos_norm):
    bench_daily = bench_norm.pct_change()
    tos_daily = tos_norm.pct_change()

    metrics = {
        'Cumulative Return': [bench_norm.iloc[-1] - 1, tos_norm.iloc[-1] - 1],
        'Stdev Daily Returns': [bench_daily.std(), tos_daily.std()],
        'Mean Daily Returns': [bench_daily.mean(), tos_daily.mean()]
    }

    df = pd.DataFrame(metrics,
                      index=['Benchmark', 'Theoretically Optimal'])
    df.to_csv(f"images/p6_results.txt", sep=',', index=False, header=True)

if __name__ == "__main__":
    sd = dt.datetime(2008, 1, 1)
    ed = dt.datetime(2009, 12, 31)
    # tos_trades = tos.testPolicy(symbol = "JPM", sd = sd, ed=ed, sv = 100000)
    # benchmark_trades = pd.DataFrame({
    #     'Symbol': ['JPM', 'JPM'],
    #     'Order': ['BUY', 'BUY'],
    #     'Shares': [1000, 0]
    # }, index=[tos_trades.index[0], tos_trades.index[-1]])
    #
    # tos_res = msc.compute_portvals(tos_trades, 100000, 0 ,0)
    # bechmark_res = msc.compute_portvals(benchmark_trades, 100000, 0 ,0)
    #
    # tos_norm = tos_res / tos_res.iloc[0]
    # bench_norm = bechmark_res / bechmark_res.iloc[0]
    #
    # generate_plot(bench_norm, tos_norm)
    # generate_metric(bench_norm, tos_norm)

    prices = get_adjusted_prices("JPM", sd, ed)
    indicator_calculator = Indicators(dataframe=prices)
    # signals = indicator_calculator.GoldenCross(5, 30)
    # generate_goldenCross(prices, indicator_calculator._sma(5), indicator_calculator._sma(30), signals)
    #
    # signals = indicator_calculator.BollingerBands(20)
    # generate_bollingerBands(prices, indicator_calculator._sma(20), indicator_calculator._std(20))
    # generate_bollingerBands_signals(signals)
    #
    # signals = indicator_calculator.CCI(20)
    # generate_CCI_signals(signals)

    signals = indicator_calculator.NineCount()
    generate_NineCount_signals(prices, signals)

    signals = indicator_calculator.Stochastic()
    generate_Stochastic_signals(prices, signals)
