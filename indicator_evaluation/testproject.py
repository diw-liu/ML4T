import TheoreticallyOptimalStrategy as tos
import marketsimcode as msc
from indicators import Indicators

import matplotlib.pyplot as plt
import pandas as pd
import datetime as dt
from util import get_data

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

    # sd = dt.datetime(2010, 1, 1)
    # ed = dt.datetime(2011, 12, 31)
    # prices = get_data(symbols, pd.date_range(sd, ed))[symbols]
    # indicator_calculator = Indicators()
    # sma_values = indicator_calculator.SMA(prices, 30)
    # print(sma_values)