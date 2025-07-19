import datetime as dt
from collections import defaultdict

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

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
        normed_vals = portvals / portvals.iloc[0]
        plt.plot(normed_vals, label=f"Impact={impact}", linewidth=2)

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

    if isinstance(positions, pd.DataFrame):
        positions = positions.squeeze()

    position_change = positions.diff().fillna(positions)
    position_change = position_change[position_change != 0]

    target_position = positions[position_change.index]
    mask = target_position != 0
    position_change = position_change[mask]

    res = pd.DataFrame({
        'Symbol': symbol,
        'Order': np.where(position_change > 0, 'BUY', 'SELL'),
        'Shares': position_change.abs().astype(int)
    }, index=position_change.index)

    res.index.name = 'Date'

    last_price_date = prices.index[-1]
    if last_price_date not in res.index:
        res.loc[last_price_date] = [symbol, 'BUY', 0]
    res.sort_index(inplace=True)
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

    plot_portfolios(
        title=f"In-sample Period Portfolio Comparison with impact",
        impact_val_pairs=inSample_data
    )

    plot_portfolios(
        title=f"Out-of-sample Period Portfolio Comparison with impact",
        impact_val_pairs=outSample_data
    )