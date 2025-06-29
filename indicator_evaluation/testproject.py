import TheoreticallyOptimalStrategy as tos
import marketsimcode as msc
from indicators import Indicators

import matplotlib.pyplot as plt
import pandas as pd
import datetime as dt
from util import get_data

def generate_goldenCross(prices, short, long, signals):
    title = 'Price and Moving Averages'
    short = short.dropna()
    long = long.dropna()

    plt.figure(figsize=(12, 6))
    plt.plot(prices, color='green', linewidth=2, label='Price')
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
    plt.plot(prices, color='green', linewidth=2, label='Price')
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
    plt.ylabel('Prices')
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
    
    symbols = ["JPM"]
    prices = get_data(symbols, pd.date_range(sd, ed))[symbols]
    indicator_calculator = Indicators(dataframe=prices)
    signals = indicator_calculator.GoldenCross(5, 30)
    generate_goldenCross(prices, indicator_calculator._sma(5), indicator_calculator._sma(30), signals)

    signals = indicator_calculator.BollingerBands(20)
    generate_bollingerBands(prices, indicator_calculator._sma(20), indicator_calculator._std(20))
    generate_bollingerBands_signals(signals)


    print(signals)
