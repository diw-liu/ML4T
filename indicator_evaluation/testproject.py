import TheoreticallyOptimalStrategy as tos
import marketsimcode as msc
from indicators import Indicators

import matplotlib.pyplot as plt
import pandas as pd
import datetime as dt
from util import get_data

def author():
    return "dliu449"

def study_group():
    return "dliu449"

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
    title = 'Golden Cross and Death Cross Signals'
    short = short.dropna()
    long = long.dropna()

    plt.figure(figsize=(12, 6))

    plt.plot(prices['Close'], color='dimgray', linewidth=1.8, label='Close Price', alpha=0.9)
    plt.plot(short, color='blue', linestyle='--', linewidth=1.5, label='Short SMA')
    plt.plot(long, color='red', linestyle='--', linewidth=1.8, label='Long SMA')

    golden_cross = signals[signals == 1].index
    death_cross = signals[signals == -1].index

    plt.scatter(golden_cross, prices.loc[golden_cross, 'Close'],
                color='limegreen', marker='^', s=100,
                edgecolor='darkgreen', linewidth=1,
                zorder=4, label='Golden Cross')

    plt.scatter(death_cross, prices.loc[death_cross, 'Close'],
                color='red', marker='v', s=100,
                edgecolor='darkred', linewidth=1,
                zorder=4, label='Death Cross')


    plt.title(title, fontsize=14, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Price', fontsize=12)
    plt.legend(loc='lower left')
    plt.grid(True, linestyle=':', alpha=0.3)

    plt.tight_layout()
    plt.savefig(f"images/{title.replace(' ', '_')}.png", dpi=300)
    plt.clf()

def generate_bollingerBands(prices, days, std, signals):
    title = 'Bollinger Bands with ±2σ'
    sma = days.dropna()
    std = std.dropna()

    upper_band = sma + (2 * std)
    lower_band = sma - (2 * std)

    plt.figure(figsize=(12, 6))

    plt.plot(prices['Close'], color='dimgray', linewidth=2, label='Close Price')
    plt.plot(upper_band, color='blue', linewidth=1.5, linestyle='--', label='Upper Band (+2σ)')
    plt.plot(lower_band, color='red', linewidth=1.5, linestyle='--', label='Lower Band (−2σ)')
    plt.plot(sma, color='orange', linewidth=1, label='Simple Moving Average (SMA)')

    buy_signals = signals[signals < 0].index
    sell_signals = signals[signals > 1].index

    plt.scatter(buy_signals, prices.loc[buy_signals, 'Close'],
                color='limegreen', marker='^', s=80,
                label='Buy Signal', zorder=3)

    plt.scatter(sell_signals, prices.loc[sell_signals, 'Close'],
                color='red', marker='v', s=80,
                label='Sell Signal', zorder=3)

    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend(loc='lower left')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.axhline(1.0, color='gray', linestyle=':', alpha=0.5)
    plt.tight_layout()

    plt.savefig(f"images/{title.replace(' ', '_')}.png", dpi=300)
    plt.clf()

def generate_bollingerBands_signals(signals):
    title = 'Bollinger Bands %B'

    plt.figure(figsize=(12, 6))

    plt.plot(signals, color='blue', linewidth=1.5, label='%B Value')

    for level in [1.0, 0.5, 0.0]:
        plt.axhline(level, color='gray', linestyle=':', alpha=0.6)

    plt.yticks([0.0, 0.5, 1.0])
    plt.ylim(min(-0.5, signals.min()), max(1.5, signals.max()))

    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Bollinger Bands %B Value')
    plt.legend(loc='lower left')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()

    plt.savefig(f"images/{title.replace(' ', '_')}.png", dpi=300)
    plt.clf()

def generate_CCI(prices, signals):
    title = 'CCI '
    plt.figure(figsize=(12, 6))

    plt.plot(prices['Close'], color='dimgray', linewidth=2, label='Close Price')

    buy_signals = signals[signals < -100].index
    sell_signals = signals[signals > 100].index

    plt.scatter(buy_signals, prices.loc[buy_signals, 'Close'],
                color='limegreen', marker='^', s=80,
                label='Buy Signal', zorder=3)

    plt.scatter(sell_signals, prices.loc[sell_signals, 'Close'],
                color='red', marker='v', s=80,
                label='Sell Signal', zorder=3)

    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.legend(loc='lower left')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.axhline(1.0, color='gray', linestyle=':', alpha=0.5)
    plt.tight_layout()

    plt.savefig(f"images/{title.replace(' ', '_')}.png", dpi=300)
    plt.clf()

def generate_CCI_signals(signals):
    title = 'CCI Indicator'

    plt.figure(figsize=(12, 6))
    plt.plot(signals, color='blue', linewidth=1.5, label='CCI ')

    plt.axhline(100, color='gray', linestyle=':', alpha=0.6)
    plt.axhline(-100, color='gray', linestyle=':', alpha=0.6)
    plt.axhline(0, color='gray', linestyle=':', alpha=0.4)

    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('CCI Value')
    plt.legend(loc='lower left')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()

    plt.savefig(f"images/{title.replace(' ', '_')}.png", dpi=300)
    plt.clf()

def generate_NineCount_signals(prices, signals):
    title = 'NineCount Trading Signals'

    plt.figure(figsize=(12, 6))
    plt.plot(prices['Close'], color='dimgray', linewidth=1.5, label='Price')

    buy_signals = signals[signals == -1].index
    sell_signals = signals[signals == 1].index

    plt.scatter(buy_signals, prices.loc[buy_signals, 'Close'],
                color='limegreen', marker='^', s=80,
                label='Buy Signal', zorder=3)

    plt.scatter(sell_signals, prices.loc[sell_signals, 'Close'],
                color='red', marker='v', s=80,
                label='Sell Signal', zorder=3)

    plt.title(title, fontsize=14, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Price', fontsize=12)
    plt.legend(loc='lower left')
    plt.grid(True, linestyle='--', alpha=0.3)

    plt.tight_layout()
    plt.savefig(f"images/{title.replace(' ', '_')}.png", dpi=300)
    plt.clf()

def generate_Stochastic_signals(prices, signals):
    title = 'Stochastic Oscillator Trading Signals'

    plt.figure(figsize=(12, 6))
    plt.plot(prices['Close'], color='dimgray', linewidth=1.5, label='Price')

    buy_signals = signals[signals == 1].index
    sell_signals = signals[signals == -1].index

    plt.scatter(buy_signals, prices.loc[buy_signals, 'Close'],
                color='limegreen', marker='^', s=80,
                label='Buy Signal (Oversold)', zorder=3)

    plt.scatter(sell_signals, prices.loc[sell_signals, 'Close'],
                color='red', marker='v', s=80,
                label='Sell Signal (Overbought)', zorder=3)

    plt.title(title, fontsize=14, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Price', fontsize=12)
    plt.legend(loc='lower left')
    plt.grid(True, linestyle='--', alpha=0.3)

    plt.tight_layout()
    plt.savefig(f"images/{title.replace(' ', '_')}.png", dpi=300)
    plt.clf()

def generate_plot(bench_norm, tos_norm):
    name = "Theoretically Optimal Strategy vs Benchmark"

    plt.figure(figsize=(12, 6))
    plt.plot(bench_norm, color='purple', label='Benchmark')
    plt.plot(tos_norm, color='red', label='Theoretically Optimal')
    plt.title(name)
    plt.xlabel('Date')
    plt.ylabel('Normalized Portfolio Value')
    plt.legend(loc='lower left')
    plt.grid(True)
    plt.savefig(f"images/{name}.png", dpi=300)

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
    tos_trades = tos.testPolicy(symbol = "JPM", sd = sd, ed=ed, sv = 100000)
    benchmark_trades = pd.DataFrame({
        'Symbol': ['JPM', 'JPM'],
        'Order': ['BUY', 'BUY'],
        'Shares': [1000, 0]
    }, index=[tos_trades.index[0], tos_trades.index[-1]])

    tos_res = msc.compute_portvals(tos_trades, 100000, 0 ,0)
    bechmark_res = msc.compute_portvals(benchmark_trades, 100000, 0 ,0)

    tos_norm = tos_res / tos_res.iloc[0]
    bench_norm = bechmark_res / bechmark_res.iloc[0]

    generate_plot(bench_norm, tos_norm)
    generate_metric(bench_norm, tos_norm)

    prices = get_adjusted_prices("JPM", sd, ed)
    indicator_calculator = Indicators(dataframe=prices)

    signals = indicator_calculator.GoldenCross(5, 30)
    generate_goldenCross(prices, indicator_calculator._sma(5), indicator_calculator._sma(30), signals)

    signals = indicator_calculator.BollingerBands(20)
    generate_bollingerBands(prices, indicator_calculator._sma(20), indicator_calculator._std(20), signals)
    generate_bollingerBands_signals(signals)

    signals = indicator_calculator.CCI(20)
    generate_CCI(prices, signals)
    generate_CCI_signals(signals)

    signals = indicator_calculator.NineCount()
    generate_NineCount_signals(prices, signals)

    signals = indicator_calculator.Stochastic()
    generate_Stochastic_signals(prices, signals)
