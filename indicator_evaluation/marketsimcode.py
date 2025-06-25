""""""
"""MC2-P1: Market simulator.  		  	   		 	 	 			  		 			 	 	 		 		 	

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

Student Name: Diwen Liu (replace with your name)  		  	   		 	 	 			  		 			 	 	 		 		 	
GT User ID: dliu449 (replace with your User ID)  		  	   		 	 	 			  		 			 	 	 		 		 	
GT ID: 904068698 (replace with your GT ID)  		  	   		 	 	 			  		 			 	 	 		 		 	
"""

import numpy as np

import pandas as pd
from util import get_data, plot_data


def author():
    return "dliu449"


def study_group():
    return "dliu449"


def compute_portvals(
        orders_df,
        start_val=1000000,
        commission=9.95,
        impact=0.005,
):
    """
    Computes the portfolio values.

    :param orders_file: Path of the order file or the file object
    :type orders_file: str or file object
    :param start_val: The starting value of the portfolio
    :type start_val: int
    :param commission: The fixed amount in dollars charged for each transaction (both entry and exit)
    :type commission: float
    :param impact: The amount the price moves against the trader compared to the historical data at each transaction
    :type impact: float
    :return: the result (portvals) as a single-column dataframe, containing the value of the portfolio for each trading day in the first column from start_date to end_date, inclusive.
    :rtype: pandas.DataFrame
    """
    # this is the function the autograder will call to test your code
    # NOTE: orders_file may be a string, or it may be a file object. Your
    # code should work correctly with either input

    orders_df = orders_df.sort_index()

    symbols = orders_df['Symbol'].unique()
    start_date = orders_df.index.min()
    end_date = orders_df.index.max()
    prices = get_data(symbols, pd.date_range(start_date, end_date))[symbols]

    cash = pd.Series(np.nan, index=prices.index)
    trades = pd.DataFrame(0, index=prices.index, columns=symbols)

    current_val = start_val
    for date, row in orders_df.iterrows():
        symbol = row['Symbol']
        shares = row['Shares']
        order_type = row['Order']

        factor = 1 + impact if order_type == 'BUY' else 1 - impact
        execution_price = prices.loc[date, symbol] * factor

        sign = 1 if order_type == 'BUY' else -1
        trades.loc[date, symbol] += sign * shares

        total_cost = sign * shares * execution_price + commission

        current_val -= total_cost
        cash.loc[date] = current_val

    cash = cash.ffill()
    positions = trades.cumsum()
    stock_value = (positions * prices).sum(axis=1)
    portvals = stock_value + cash
    return portvals
