import datetime as dt
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

import ManualStrategy as ms
import StrategyLearner as sl
import marketsimcode as msc

from util import get_data

def author():
    return "dliu449"

def study_group():
    return "dliu449"

def plot_portfolios(title, manual_vals, learner_vals, benchmark_vals):
    plt.figure(figsize=(12, 6))
    plt.plot(manual_vals, 'r-', label='Manual Strategy')
    plt.plot(learner_vals, 'b-', label='Strategy Learner')
    plt.plot(benchmark_vals, 'g-', label='Benchmark')
    plt.title(title)
    plt.xlabel('Date')
    plt.ylabel('Normalized Portfolio Value')
    plt.legend()
    plt.grid()
    plt.savefig(f"images/{title.replace(' ', '_')}.png", dpi=300, bbox_inches="tight")
    plt.clf()
    plt.close()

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

    learner_strategy.add_evidence(symbol, dt.datetime(2008, 1, 1), dt.datetime(2009, 12, 31))

    for title, sd, ed in periods:
        manual_trades = manual_strategy.testPolicy(symbol, sd=sd, ed=ed, sv=sv)
        learner_trades = learner_strategy.testPolicy(symbol, sd=sd, ed=ed, sv=sv)

        manual_order = generate_order(manual_trades, symbol, sd, ed)
        learner_order = generate_order(learner_trades, symbol, sd, ed)
        benchmark_order = pd.DataFrame({
            'Symbol': [symbol, symbol],
            'Order': ['BUY', 'BUY'],
            'Shares': [1000, 0]
        }, index=[manual_order.index[0], manual_order.index[-1]])

        manual_vals = msc.compute_portvals(manual_order)
        learner_vals = msc.compute_portvals(learner_order)
        benchmark_vals = msc.compute_portvals(benchmark_order)

        plot_portfolios(
            title=f"{title} Period Portfolio Comparison",
            manual_vals=manual_vals / manual_vals.iloc[0],
            learner_vals=learner_vals / learner_vals.iloc[0],
            benchmark_vals=benchmark_vals / benchmark_vals.iloc[0]
        )
