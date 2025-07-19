import pandas as pd
import datetime as dt
import matplotlib.pyplot as plt

import ManualStrategy as ms
import StrategyLearner as sl
import marketsimcode as msc

from matplotlib.lines import Line2D
from util import get_data

def generate_plot(strat_norm, bench_norm, strat_order, period_type, strategy_type):
    name = f"{period_type} period - {strategy_type} vs Benchmark"
    plt.figure(figsize=(14, 7))

    plt.plot(strat_norm, color='red', linewidth=2, label=strategy_type)
    plt.plot(bench_norm, color='purple', linewidth=2, label='Benchmark')

    long_entries = strat_order[strat_order['Order'] == "BUY"].index
    short_entries = strat_order[strat_order['Order'] == "SELL"].index

    for date in long_entries:
        plt.axvline(x=date, color='#1f77b4', linestyle='-', alpha=0.7, linewidth=1)

    for date in short_entries:
        plt.axvline(x=date, color='black', linestyle='-', alpha=0.7, linewidth=1)

    legend_elements = [
        Line2D([0], [0], color='red', lw=2, label=strategy_type),
        Line2D([0], [0], color='purple', lw=2, label='Benchmark'),
        Line2D([0], [0], color='#1f77b4', lw=1, label='LONG Entry'),
        Line2D([0], [0], color='black', lw=1, label='SHORT Entry')
    ]

    plt.title(name, fontsize=14)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Normalized Portfolio Value', fontsize=12)
    plt.legend(handles=legend_elements, loc='best', fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.7)

    strat_cum_ret = strat_norm.iloc[-1] - 1
    bench_cum_ret = bench_norm.iloc[-1] - 1
    plt.figtext(0.02, 0.02,
                f"{strategy_type} CR: {strat_cum_ret:.6f}\nBenchmark CR: {bench_cum_ret:.6f}",
                bbox={"facecolor": "white", "alpha": 0.7, "pad": 5},
                fontsize=10, ha='left')

    plt.savefig(f"images/{name.replace(' ', '_')}.png", dpi=300, bbox_inches='tight')
    plt.clf()

def generate_metric(strat_norm, bench_norm, period_type, strategy_type):
    name = f"{period_type} period - {strategy_type} table"
    strat_daily = strat_norm.pct_change()
    bench_daily = bench_norm.pct_change()

    metrics = {
        'Cumulative Return': [bench_norm.iloc[-1] - 1, bench_norm.iloc[-1] - 1],
        'Stdev Daily Returns': [bench_daily.std(), strat_daily.std()],
        'Mean Daily Returns': [bench_daily.mean(), strat_daily.mean()]
    }

    df = pd.DataFrame(metrics,
                      index=['Benchmark', 'Manual Strategy'])
    df.to_csv(f"images/{name.replace(' ', '_')}.txt", sep=',', index=False, header=True)


def generate_order(positions, symbol, sd, ed):
    prices = get_data([symbol], pd.date_range(sd, ed))[symbol]
    orders_list = []
    current_position = 0

    if isinstance(positions, pd.DataFrame):
        positions = positions.squeeze()

    for date, target_position in positions.items():
        if date in prices.index:
            if target_position != 0 and current_position != target_position:
                change = target_position - current_position
                orders_list.append({
                    'Date': date,
                    'Symbol': symbol,
                    'Order': "BUY" if change > 0 else "SELL",
                    'Shares': abs(change)
                })
                current_position = target_position
    res = pd.DataFrame(orders_list)

    if res.empty:
        res = pd.DataFrame(columns=['Date', 'Symbol', 'Order', 'Shares'])
    else:
        res.set_index('Date', inplace=True)

    last_price_date = prices.index[-1]

    if last_price_date not in res.index:
        new_row = pd.DataFrame({
            'Date': [last_price_date],
            'Symbol': [symbol],
            'Order': ['HOLD'],  # Neutral operation
            'Shares': [0]
        })
        new_row.set_index('Date', inplace=True)
        res = pd.concat([res, new_row])

    return res

def evaluate_performance(strategy, symbol, sd, ed, sv):
    prices = get_data([symbol], pd.date_range(sd, ed))[symbol]
    strat_trades = strategy.testPolicy(symbol, sd=sd, ed=ed, sv=sv)

    strat_order = generate_order(strat_trades, symbol, sd, ed)
    benchmark_order = pd.DataFrame({
        'Symbol': [symbol, symbol],
        'Order': ['BUY', 'BUY'],
        'Shares': [1000, 0]
    }, index=[prices.index[0], prices.index[-1]])

    strat_vals = msc.compute_portvals(strat_order)
    benchmark_vals = msc.compute_portvals(benchmark_order)

    return (
        strat_vals / strat_vals.iloc[0],
        benchmark_vals / benchmark_vals.iloc[0],
        strat_order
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

    for period, sd, ed in periods:
        strat_norm, bench_norm, strat_order = evaluate_performance(
            manual_strategy, symbol, sd, ed, sv
        )
        generate_plot(strat_norm, bench_norm, strat_order, period, "Manual Strategy")
        generate_metric(strat_norm, bench_norm, period, "Manual Strategy")

    learner_strategy.add_evidence(symbol, dt.datetime(2008, 1, 1), dt.datetime(2009, 12, 31))

    for period, sd, ed in periods:
        strat_norm, bench_norm, strat_trades = evaluate_performance(
            learner_strategy, symbol, sd, ed, sv
        )
        generate_plot(strat_norm, bench_norm, strat_trades,  period, "Strategy Learner")
        generate_metric(strat_norm, bench_norm,  period, "Strategy Learner")