import datetime as dt
from collections import defaultdict

import matplotlib.pyplot as plt
import pandas as pd

import StrategyLearner as sl
import marketsimcode as msc

from util import get_data

def author():
    return "dliu449"

def study_group():
    return "dliu449"

def plot_portfolios(title, impact_val_pairs):
    plt.figure(figsize=(14, 7))

    for impact, portvals in impact_val_pairs:
        cum_ret = portvals.iloc[-1] - 1
        plt.plot(portvals, label=f"Impact={impact} CR: {cum_ret:.6f}", linewidth=2)

    plt.title(title, fontsize=14)
    plt.xlabel("Date", fontsize=12)
    plt.ylabel("Normalized Portfolio Value", fontsize=12)
    plt.legend(loc="best", fontsize=10)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()

    plt.savefig(f"images/{title.replace(' ', '_')}.png", dpi=300, bbox_inches="tight")
    plt.clf()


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

def average_runs(runs_dict):
    avg_results = []
    for impact, runs in runs_dict.items():
        if not runs:
            continue

        combined = pd.concat(runs, axis=1)
        avg = combined.mean(axis=1)
        avg_results.append((impact, avg))
    return avg_results

def generate_metric(impact_val_pairs, period_type):
    results = []

    for impact, portvals in impact_val_pairs:
        normed = portvals / portvals.iloc[0]
        daily_returns = normed.pct_change().dropna()

        cum_return = normed.iloc[-1] - 1
        stdev_return = daily_returns.std()

        results.append({
            'Impact': impact,
            'Cumulative Return': cum_return,
            'Stdev Daily Returns': stdev_return
        })

    df = pd.DataFrame(results)

    name = f"{period_type} period metrics"
    df.to_csv(f"images/{name.replace(' ', '_')}.csv", index=False)

if __name__ == "__main__":
    print("Remember Q from Star Trek? Well, this isn't him")

    learner_strategy = sl.StrategyLearner()

    sv = 100000
    symbol = "JPM"

    periods = [
        ("In-sample", dt.datetime(2008, 1, 1), dt.datetime(2009, 12, 31)),
        ("Out-of-sample", dt.datetime(2010, 1, 1), dt.datetime(2011, 12, 31))
    ]

    impacts = [0, 0.0001, 0.001, 0.01, 0.1, 1, 5]
    num_runs = 10

    inSample_runs = defaultdict(list)
    outSample_runs = defaultdict(list)

    for impact in impacts:
        for run in range(num_runs):
            learner_strategy = sl.StrategyLearner(impact=impact)
            learner_strategy.add_evidence(symbol, dt.datetime(2008, 1, 1), dt.datetime(2009, 12, 31))

            for title, sd, ed in periods:
                learner_trades = learner_strategy.testPolicy(symbol, sd=sd, ed=ed, sv=sv)
                learner_order = generate_order(learner_trades, symbol, sd, ed)

                if not learner_order.empty:
                    learner_vals = msc.compute_portvals(learner_order)

                    normed_vals = learner_vals / learner_vals.iloc[0]

                    if title == "In-sample":
                        inSample_runs[impact].append(normed_vals)
                    else:
                        outSample_runs[impact].append(normed_vals)

    inSample_data = average_runs(inSample_runs)
    outSample_data = average_runs(outSample_runs)

    generate_metric(inSample_data, "In-sample")
    generate_metric(outSample_data, "Out-of-sample")

    plot_portfolios(
        title=f"In-sample Period Portfolio Comparison with impact",
        impact_val_pairs=inSample_data
    )

    plot_portfolios(
        title=f"Out-of-sample Period Portfolio Comparison with impact",
        impact_val_pairs=outSample_data
    )