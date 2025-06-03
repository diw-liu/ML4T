""""""  		  	   		 	 	 			  		 			 	 	 		 		 	
"""Assess a betting strategy.  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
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
import matplotlib.pyplot as plt

def author():  		  	   		 	 	 			  		 			 	 	 		 		 	
    """  		  	   		 	 	 			  		 			 	 	 		 		 	
    :return: The GT username of the student  		  	   		 	 	 			  		 			 	 	 		 		 	
    :rtype: str  		  	   		 	 	 			  		 			 	 	 		 		 	
    """  		  	   		 	 	 			  		 			 	 	 		 		 	
    return "dliu449"  # replace tb34 with your Georgia Tech username.
  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
def gtid():  		  	   		 	 	 			  		 			 	 	 		 		 	
    """  		  	   		 	 	 			  		 			 	 	 		 		 	
    :return: The GT ID of the student  		  	   		 	 	 			  		 			 	 	 		 		 	
    :rtype: int  		  	   		 	 	 			  		 			 	 	 		 		 	
    """  		  	   		 	 	 			  		 			 	 	 		 		 	
    return 904068698  # replace with your GT ID number
  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
def get_spin_result(win_prob):  		  	   		 	 	 			  		 			 	 	 		 		 	
    """  		  	   		 	 	 			  		 			 	 	 		 		 	
    Given a win probability between 0 and 1, the function returns whether the probability will result in a win.  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
    :param win_prob: The probability of winning  		  	   		 	 	 			  		 			 	 	 		 		 	
    :type win_prob: float  		  	   		 	 	 			  		 			 	 	 		 		 	
    :return: The result of the spin.  		  	   		 	 	 			  		 			 	 	 		 		 	
    :rtype: bool  		  	   		 	 	 			  		 			 	 	 		 		 	
    """  		  	   		 	 	 			  		 			 	 	 		 		 	
    result = False  		  	   		 	 	 			  		 			 	 	 		 		 	
    if np.random.random() <= win_prob:  		  	   		 	 	 			  		 			 	 	 		 		 	
        result = True  		  	   		 	 	 			  		 			 	 	 		 		 	
    return result  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
  		  	   		 	 	 			  		 			 	 	 		 		 	
def test_code():  		  	   		 	 	 			  		 			 	 	 		 		 	
    """  		  	   		 	 	 			  		 			 	 	 		 		 	
    Method to test your code  		  	   		 	 	 			  		 			 	 	 		 		 	
    """  		  	   		 	 	 			  		 			 	 	 		 		 	
    win_prob = 0.60  # set appropriately to the probability of a win  		  	   		 	 	 			  		 			 	 	 		 		 	
    np.random.seed(gtid())  # do this only once
    # print(get_spin_result(win_prob))  # test the roulette spin
    # add your code here to implement the experiments
    doFigure1(win_prob)
    doFigure2N3(win_prob)
    doFigure4N5(win_prob)

def plotGraph(data, std, graphtitle, type):
    plt.plot(data, label=type)
    plt.plot(data + std, label= type + ' + Std')
    plt.plot(data - std, label= type + ' - Std')

    plt.xlim(0, 300)
    plt.ylim(-256, 300)

    plt.title(graphtitle)
    plt.xlabel("Spin #")
    plt.ylabel(type + " Value of Winnings")
    plt.grid(True)
    plt.legend()

    plt.savefig(f"images/{graphtitle}.png", dpi=300)

    plt.clf()
    # plt.show()

def doFigure4N5(win_prob):
    res = []
    for i in range(1000):
        res.append(runEpisodesReal(win_prob))

    df = pd.DataFrame(res)
    # print((df.iloc[:, -1] >= 80).sum())
    # print((df.iloc[:, -1] >= 80).sum() / 1000)
    # print(df.iloc[:, -1].sum())
    # print(df.iloc[:, -1].sum() / 1000)

    median = df.median(axis=0)
    mean = df.mean(axis=0)
    std = df.std(axis=0)

    # print(mean + std)
    # print(mean - std)

    plotGraph(mean, std, "Figure 4 - 1000 Episodes Mean Realistic", "Mean")
    plotGraph(median, std, "Figure 5 - 1000 Episodes Median Realistic", "Median")

def doFigure2N3(win_prob):
    res = []
    for i in range(1000):
        res.append(runEpisodes(win_prob))

    df = pd.DataFrame(res)
    # print((df.iloc[:, -1] >= 80).sum())
    # print((df.iloc[:, -1] >= 80).sum() / 1000)
    # print(df.iloc[:, -1].sum())
    # print(df.iloc[:, -1].sum() / 1000)

    median = df.median(axis=0)
    mean = df.mean(axis=0)
    std = df.std(axis=0)

    # print(mean + std)
    # print(mean - std)

    plotGraph(mean, std, "Figure 2 - 1000 Episodes Mean", "Mean")
    plotGraph(median, std, "Figure 3 - 1000 Episodes Median", "Median")

def doFigure1(win_prob):
    res = []
    for i in range(10):
        res.append(runEpisodes(win_prob))

    for i in range(len(res)):
        plt.plot(res[i], label='Episode ' + str(i + 1))

    plt.xlim(0, 300)
    plt.ylim(-256, 100)

    plt.title("Figure 1 - 10 Episodes")
    plt.xlabel("Spin #")
    plt.ylabel("Winning")
    plt.grid(True)
    plt.legend()

    plt.savefig("images/Figure 1 - 10 Episodes.png", dpi=300)

    plt.clf()
    # plt.show()

def runEpisodes(win_prob):
    a = np.zeros(1001)
    spin_count = 1
    episode_winnings = 0
    while episode_winnings < 80 and spin_count < len(a):
        won = False
        bet_amount = 1

        while not won and spin_count < len(a):
            won = get_spin_result(win_prob)
            if won:
                episode_winnings += bet_amount
            else:
                episode_winnings -= bet_amount
                bet_amount *= 2
            a[spin_count] = episode_winnings
            spin_count += 1

    if spin_count < len(a): a[spin_count:] = a[spin_count - 1]
    return a

def runEpisodesReal(win_prob):
    a = np.zeros(1001)
    spin_count = 1
    episode_winnings = 0

    while -256 < episode_winnings < 80 and spin_count < len(a):
        won = False
        bet_amount = 1

        while not won and spin_count < len(a) and episode_winnings > -256:
            won = get_spin_result(win_prob)
            if won:
                episode_winnings += bet_amount
            else:
                episode_winnings -= bet_amount
                bet_amount = min(episode_winnings + 256, bet_amount * 2)
            a[spin_count] = -256 if episode_winnings <= -256 else episode_winnings
            spin_count += 1

    if spin_count < len(a): a[spin_count:] = a[spin_count - 1]
    return a

if __name__ == "__main__":
    test_code()
