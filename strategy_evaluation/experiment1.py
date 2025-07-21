import datetime as dt
import pandas as pd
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
    plt.figure(figsize=(14, 7))

    manual_cum_ret = manual_vals.iloc[-1] - 1
    learner_cum_ret = learner_vals.iloc[-1] - 1
    benchmark_cum_ret = benchmark_vals.iloc[-1] - 1

    plt.plot(manual_vals, 'r-', label=f"Manual Strategy CR: {manual_cum_ret:.6f}")
    plt.plot(learner_vals, 'b-', label=f"Strategy Learner CR:  CR: {learner_cum_ret:.6f}")
    plt.plot(benchmark_vals, 'g-', label=f"Benchmark CR: {benchmark_cum_ret:.6f}")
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
