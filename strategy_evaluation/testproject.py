import pandas as pd
import matplotlib.pyplot as plt
import datetime as dt

import ManualStrategy as ms
import StrategyLearner as sl
import tools.marketsim as msc
import tools.TheoreticallyOptimalStrategy as tos


def generate_plot(strat_norm, bench_norm, trades, period_type):
    name = f"{period_type} vs Benchmark"
    plt.figure(figsize=(14, 7))

    # Plot portfolio values
    plt.plot(strat_norm, color='red', linewidth=2, label='Manual Strategy')
    plt.plot(bench_norm, color='purple', linewidth=2, label='Benchmark')

    # Extract entry points from trades
    long_entries = trades[trades['Order'] == "BUY"].index
    short_entries = trades[trades['Order'] == "SELL"].index

    # Add vertical lines for entry points
    for date in long_entries:
        plt.axvline(x=date, color='blue', linestyle='-', alpha=0.7, linewidth=1)

    for date in short_entries:
        plt.axvline(x=date, color='black', linestyle='-', alpha=0.7, linewidth=1)

    # Create custom legend handles
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], color='red', lw=2, label='Manual Strategy'),
        Line2D([0], [0], color='purple', lw=2, label='Benchmark'),
        Line2D([0], [0], color='blue', lw=1, label='LONG Entry'),
        Line2D([0], [0], color='black', lw=1, label='SHORT Entry')
    ]

    # Configure plot
    plt.title(name, fontsize=14)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Normalized Portfolio Value', fontsize=12)
    plt.legend(handles=legend_elements, loc='best', fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.7)

    # Add performance metrics to plot
    strat_cum_ret = strat_norm.iloc[-1] - 1
    bench_cum_ret = bench_norm.iloc[-1] - 1
    plt.figtext(0.15, 0.15,
                f"Manual Strategy CR: {strat_cum_ret:.6f}\nBenchmark CR: {bench_cum_ret:.6f}",
                bbox={"facecolor": "white", "alpha": 0.7, "pad": 5},
                fontsize=10)

    # Save and clear
    plt.savefig(f"images/{name}.png", dpi=300, bbox_inches='tight')
    plt.clf()

def generate_metric(strat_norm, bench_norm, period_type):
    name = period_type + "table"
    strat_daily = strat_norm.pct_change()
    bench_daily = bench_norm.pct_change()

    metrics = {
        'Cumulative Return': [bench_norm.iloc[-1] - 1, bench_norm.iloc[-1] - 1],
        'Stdev Daily Returns': [bench_daily.std(), strat_daily.std()],
        'Mean Daily Returns': [bench_daily.mean(), strat_daily.mean()]
    }

    df = pd.DataFrame(metrics,
                      index=['Benchmark', 'Manual Strategy'])
    df.to_csv(f"images/{name}.txt", sep=',', index=False, header=True)

def evaluate_performance(strategy, symbol, sd, ed, sv, title):
    strat_trades = strategy.testPolicy(symbol, sd=sd, ed=ed, sv=sv)
    benchmark_trades = pd.DataFrame({
        'Symbol': [symbol, symbol],
        'Order': ['BUY', 'BUY'],
        'Shares': [1000, 0]
    }, index=[strat_trades.index[0], strat_trades.index[-1]])

    strat_vals = msc.compute_portvals(strat_trades)
    benchmark_vals = msc.compute_portvals(benchmark_trades)

    return (
        strat_vals / strat_vals.iloc[0],
        benchmark_vals / benchmark_vals.iloc[0],
        strat_trades,
        title
    )

if __name__ == "__main__":
    print("Remember Q from Star Trek? Well, this isn't him")

    manual_strategy = ms.ManualStrategy()
    learner_strategy = sl.StrategyLearner()

    sv = 100000
    symbol = "JPM"

    periods = [
        ("In-sample", dt.datetime(2008, 1, 1), dt.datetime(2009, 12, 31)),
        ("Out-of-sample", dt.datetime(2010, 1, 1), dt.datetime(2011, 12, 31))
    ]

    # for title, sd, ed in periods:
    #     strat_norm, bench_norm, strat_trades, period_title = evaluate_performance(
    #         manual_strategy, symbol, sd, ed, sv,f"{title} period - Manual Strategy"
    #     )
    #     generate_plot(strat_norm, bench_norm, strat_trades, period_title)
    #     generate_metric(strat_norm, bench_norm, period_title)

    for title, sd, ed in periods:
        if title == "In-sample":
            learner_strategy.add_evidence(symbol, dt.datetime(2008, 1, 1), dt.datetime(2009, 12, 31))
        else:
            strat_norm, bench_norm, strat_trades, period_title = evaluate_performance(
                learner_strategy, symbol, sd, ed, sv, f"{title} period - Strategy Learner"
            )
            generate_plot(strat_norm, bench_norm, strat_trades, period_title)
            generate_metric(strat_norm, bench_norm, period_title)