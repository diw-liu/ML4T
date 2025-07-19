""""""
"""  		  	   		 	 	 			  		 			 	 	 		 		 	
Template for implementing StrategyLearner  (c) 2016 Tucker Balch  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
Copyright 2018, Georgia Institute of Technology (Georgia Tech)  		  	   		 	 	 			  		 			 	 	 		 		 	
Atlanta, Georgia 30332  		  	   		 	 	 			  		 			 	 	 		 		 	
All Rights Reserved  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
Template code for CS 4646/7646  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
Georgia Tech asserts copyright ownership of this template and all derivative  		  	   		 	 	 			  		 			 	 	 		 		 	
works, including solutions to the projects assigned in this course. Students  		  	   		 	 	 			  		 			 	 	 		 		 	
and other users of this template code are advised not to share it with others  		  	   		 	 	 			  		 			 	 	 		 		 	
or to make it available on publicly viewable websites including repositories  		  	   		 	 	 			  		 			 	 	 		 		 	
such as github and gitlab.  This copyright statement should not be removed  		  	   		 	 	 			  		 			 	 	 		 		 	
or edited.  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
We do grant permission to share solutions privately with non-students such  		  	   		 	 	 			  		 			 	 	 		 		 	
as potential employers. However, sharing with other current or future  		  	   		 	 	 			  		 			 	 	 		 		 	
students of CS 7646 is prohibited and subject to being investigated as a  		  	   		 	 	 			  		 			 	 	 		 		 	
GT honor code violation.  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
-----do not edit anything above this line---  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
Student Name: Tucker Balch (replace with your name)  		  	   		 	 	 			  		 			 	 	 		 		 	
GT User ID: tb34 (replace with your User ID)  		  	   		 	 	 			  		 			 	 	 		 		 	
GT ID: 900897987 (replace with your GT ID)  		  	   		 	 	 			  		 			 	 	 		 		 	
"""  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
import datetime as dt
  		  	   		 	 	 			  		 			 	 	 		 		 	
import pandas as pd

from util import get_data
from indicators import Indicators
from QLearner import QLearner

class StrategyLearner(object):  		  	   		 	 	 			  		 			 	 	 		 		 	
    """  		  	   		 	 	 			  		 			 	 	 		 		 	
    A strategy learner that can learn a trading policy using the same indicators used in ManualStrategy.  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
    :param verbose: If “verbose” is True, your code can print out information for debugging.  		  	   		 	 	 			  		 			 	 	 		 		 	
        If verbose = False your code should not generate ANY output.  		  	   		 	 	 			  		 			 	 	 		 		 	
    :type verbose: bool  		  	   		 	 	 			  		 			 	 	 		 		 	
    :param impact: The market impact of each transaction, defaults to 0.0  		  	   		 	 	 			  		 			 	 	 		 		 	
    :type impact: float  		  	   		 	 	 			  		 			 	 	 		 		 	
    :param commission: The commission amount charged, defaults to 0.0  		  	   		 	 	 			  		 			 	 	 		 		 	
    :type commission: float  		  	   		 	 	 			  		 			 	 	 		 		 	
    """  		  	   		 	 	 			  		 			 	 	 		 		 	
    # constructor  		  	   		 	 	 			  		 			 	 	 		 		 	
    def __init__(self, verbose=False, impact=0.0, commission=0.0):
        """  		  	   		 	 	 			  		 			 	 	 		 		 	
        Constructor method  		  	   		 	 	 			  		 			 	 	 		 		 	
        """  		  	   		 	 	 			  		 			 	 	 		 		 	
        self.verbose = verbose  		  	   		 	 	 			  		 			 	 	 		 		 	
        self.impact = impact  		  	   		 	 	 			  		 			 	 	 		 		 	
        self.commission = commission  		  	   		 	 	 			  		 			 	 	 		 		 	
        self.ql = None

    def author(self):
        return "dliu449"

    def study_group(self):
        return "dliu449"

    def compute_states(self, adjusted_prices):
        indicators = Indicators(adjusted_prices)

        gc = indicators.GoldenCross(1, 10)
        bb_raw = indicators.BollingerBands(10)
        cci_raw = indicators.CCI(20)
        nine = indicators.NineCount()
        stoch = indicators.Stochastic()

        bb = bb_raw.apply(lambda x: -1 if x < -1.0 else (1 if x > 1.0 else 0))
        cci = cci_raw.apply(lambda x: -1 if x < -100 else (1 if x > 100 else 0))
        nine_signal = nine.apply(lambda x: -1 if x < -8 else (1 if x > 8 else 0))
        stoch_signal = stoch.apply(lambda x: -1 if x < 20 else (1 if x > 80 else 0))

        signals = pd.DataFrame({
            'GC': gc,
            'BB': bb,
            'CCI': cci,
            'NINE': nine_signal,
            'STOCH': stoch_signal
        }, index=adjusted_prices.index).dropna()

        states = (signals['GC'] + 1) + \
                 (signals['BB'] + 1) * 3 + \
                 (signals['CCI'] + 1) * 9 + \
                 (signals['NINE'] + 1) * 27 + \
                 (signals['STOCH'] + 1) * 81

        return states.clip(0, 242).astype(int), signals.index

    def add_evidence(self, symbol="IBM", sd=dt.datetime(2008, 1, 1), ed=dt.datetime(2009, 1, 1), sv=100000):
        adjusted_prices = self.get_adjusted_prices(symbol, sd, ed)
        states, valid_dates = self.compute_states(adjusted_prices)
        prices = adjusted_prices['Close'].loc[valid_dates]
        states_arr = states.values.astype(int)
        prices_arr = prices.values

        self.ql = QLearner(num_states=243, num_actions=3,
           alpha=0.2, gamma=0.9, rar=0.5, radr=0.99,
           dyna=0, verbose=False)

        epochs = 10
        for _ in range(epochs):
            current_position = 0
            action = self.ql.querysetstate(states_arr[0])
            for t in range(len(states_arr) - 1):
                desired_position = action - 1
                trade_shares = (desired_position - current_position) * 1000
                current_position = desired_position

                reward = (current_position * 1000) * (prices_arr[t + 1] - prices_arr[t]) \
                         - (self.impact * abs(trade_shares) * prices_arr[t]) \
                         - (self.commission if trade_shares != 0 else 0)

                action = self.ql.query(states_arr[t + 1], reward)

    def testPolicy(self, symbol="IBM", sd=dt.datetime(2009, 1, 1), ed=dt.datetime(2010, 1, 1), sv=100000):
        dates = pd.date_range(sd, ed)
        trades = pd.DataFrame(0, index=dates, columns=[symbol])

        prices = self.get_adjusted_prices(symbol, sd, ed)
        states, valid_dates = self.compute_states(prices)
        states_arr = states.values.astype(int)

        old_rar = self.ql.rar
        self.ql.rar = 0
        current_position = 0

        for i, date in enumerate(valid_dates):
            state = states_arr[i]
            action = self.ql.querysetstate(state)
            desired_position = action - 1
            trade = (desired_position - current_position) * 1000
            current_position = desired_position
            trades.loc[date, symbol] = trade

        self.ql.rar = old_rar
        return trades

    def get_adjusted_prices(self, symbol, sd, ed):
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

  		  	   		 	 	 			  		 			 	 	 		 		 	
if __name__ == "__main__":  		  	   		 	 	 			  		 			 	 	 		 		 	
    print("One does not simply think up a strategy")  		  	   		 	 	 			  		 			 	 	 		 		 	
