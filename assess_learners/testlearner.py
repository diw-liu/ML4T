""""""  		  	   		 	 	 			  		 			 	 	 		 		 	
"""  		  	   		 	 	 			  		 			 	 	 		 		 	
Test a learner.  (c) 2015 Tucker Balch  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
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
"""  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
import math  		  	   		 	 	 			  		 			 	 	 		 		 	
import sys  		  	   		 	 	 			  		 			 	 	 		 		 	
import time

import numpy as np  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
import LinRegLearner as lrl  		  	   		 	 	 			  		 			 	 	 		 		 	
import DTLearner as dt
import RTLearner as rt
import BagLearner as bl
import InsaneLearner as it
import matplotlib.pyplot as plt

def mean_absolute_error(y_true, y_pred):
    return np.mean(np.abs(y_true - y_pred))

def plot_graph(inputs, title, xlabel, ylabel):
    plt.figure(figsize=(12, 8))

    for i, (data, label) in enumerate(inputs):
        x = np.arange(1, len(data) + 1)
        group_idx = i // 2
        linestyle = '-' if i % 2 == 0 else '--'
        plt.plot(x, data,
                 label=label,
                 linestyle=linestyle,
                 color=f'C{group_idx}')

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True)
    plt.legend()

    plt.savefig(f"images/{title}.png", dpi=300)

    # plt.show()
    plt.clf()

def training(learner, train_x, train_y):
    learner.add_evidence(train_x, train_y)
    pred_y = learner.query(train_x)  # get the predictions
    rmse = math.sqrt(((train_y - pred_y) ** 2).sum() / train_y.shape[0])
    # print()
    # print("In sample results")
    # print(f"RMSE: {rmse}")
    c = np.corrcoef(pred_y, y=train_y)
    # print(f"corr: {c[0,1]}")
    return rmse

def quering(learner, test_x, test_y):
    pred_y = learner.query(test_x)  # get the predictions
    rmse = math.sqrt(((test_y - pred_y) ** 2).sum() / test_y.shape[0])
    # print()
    # print("Out of sample results")
    # print(f"RMSE: {rmse}")
    c = np.corrcoef(pred_y, y=test_y)
    # print(f"corr: {c[0,1]}")
    return rmse

def computeData(data):
    # compute how much of the data is training and testing
    train_rows = int(0.6 * data.shape[0])
    test_rows = data.shape[0] - train_rows

    # separate out training and testing data
    train_x = data[:train_rows, 0:-1]
    train_y = data[:train_rows, -1]
    test_x = data[test_rows:, 0:-1]
    test_y = data[test_rows:, -1]

    print(f"{test_x.shape}")
    print(f"{test_y.shape}")

    return train_x, train_y, test_x, test_y

def doDTLearner(N, data):
    train_x, train_y, test_x, test_y = computeData(data)

    train_error = np.empty(N)
    test_error = np.empty(N)

    for i in range(1, N+1):
        learner = dt.DTLearner(leaf_size=i, verbose=False)
        train_error[i-1] = training(learner, train_x, train_y)
        test_error[i-1] = quering(learner, test_x, test_y)

    inputs = [
        tuple([train_error, "Train Data RMSE"]),
        tuple([test_error, "Test Data RMSE"])
    ]
    plot_graph( inputs,"DT Learner RMSE vs Leaf Size", "Leaf Size", "RMSE")

def doBagLearner(N, data):
    train_x, train_y, test_x, test_y = computeData(data)

    inputs = []
    bags = [1, 5, 10, 20]
    for bag in bags:
        train_error = np.empty(N)
        test_error = np.empty(N)
        for i in range(1, N+1):
            learner = bl.BagLearner(learner=dt.DTLearner, kwargs={"leaf_size": i}, bags=bag, boost=False, verbose=False)
            train_error[i-1] = training(learner, train_x, train_y)
            test_error[i-1] = quering(learner, test_x, test_y)
        inputs.append(tuple([train_error, "Train Data RMSE for bag " + str(bag)]),)
        inputs.append(tuple([test_error, "Test Data RMSE for bag " + str(bag)]), )

    plot_graph( inputs,"Bag Learner RMSE vs Leaf Size", "Leaf Size", "RMSE")

def computeTimeMetric(N, data):
    train_x, train_y, test_x, test_y = computeData(data)

    DT_times = np.empty(N)
    RT_times = np.empty(N)

    for i in range(1, N+1):
        learner = dt.DTLearner(leaf_size=i, verbose=False)
        time_start = time.time()
        training(learner, train_x, train_y)
        time_end = time.time()
        DT_times[i-1] = time_end - time_start

    for i in range(1, N+1):
        learner = rt.RTLearner(leaf_size=i, verbose=False)
        time_start = time.time()
        training(learner, train_x, train_y)
        time_end = time.time()
        RT_times[i-1] = time_end - time_start

    inputs = [
        tuple([DT_times, "DT Learner Training Time (s)"]),
        tuple([RT_times, "RT Learner Training Time (s)"])
    ]
    plot_graph( inputs,"Training Time for Learner", "Leaf Size", "Time (s)")

def computeMAE(N, data):
    train_x, train_y, test_x, test_y = computeData(data)

    DT_train_MAE = np.empty(N)
    DT_test_MAE = np.empty(N)
    RT_train_MAE = np.empty(N)
    RT_test_MAE = np.empty(N)

    for i in range(1, N+1):
        learner = dt.DTLearner(leaf_size=i, verbose=False)
        learner.add_evidence(train_x, train_y)
        train_pred_Y = learner.query(train_x)
        DT_train_MAE[i-1] = mean_absolute_error(train_y, train_pred_Y)
        test_pred_Y = learner.query(test_x)
        DT_test_MAE[i-1] = mean_absolute_error(test_y, test_pred_Y)

    for i in range(1, N+1):
        learner = rt.RTLearner(leaf_size=i, verbose=False)
        learner.add_evidence(train_x, train_y)
        train_pred_Y = learner.query(train_x)
        RT_train_MAE[i - 1] = mean_absolute_error(train_y, train_pred_Y)
        test_pred_Y = learner.query(test_x)
        RT_test_MAE[i - 1] = mean_absolute_error(test_y, test_pred_Y)

    inputs = [
        tuple([DT_train_MAE, "DT Learner Training MAE"]),
        tuple([DT_test_MAE, "DT Learner Testing MAE"]),
        tuple([RT_train_MAE, "RT Learner Training MAE"]),
        tuple([RT_test_MAE, "RT Learner Testing MAE"])
    ]
    plot_graph( inputs,"MAE for Learner", "Leaf Size", "MAE")

if __name__ == "__main__":
    if len(sys.argv) != 2:  		  	   		 	 	 			  		 			 	 	 		 		 	
        print("Usage: python testlearner.py <filename>")  		  	   		 	 	 			  		 			 	 	 		 		 	
        sys.exit(1)  		  	   		 	 	 			  		 			 	 	 		 		 	
    inf = open(sys.argv[1])
    data = np.array(
        [list(map(float, s.strip().split(",")[1:])) for s in inf.readlines()[1:]]
    )

    doDTLearner(50, data)
    doBagLearner(50, data)
    computeTimeMetric(50, data)
    computeMAE(50, data)