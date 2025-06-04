""""""
from random import shuffle

"""  		  	   		 	 	 			  		 			 	 	 		 		 	
A simple wrapper for linear regression.  (c) 2015 Tucker Balch  		  	   		 	 	 			  		 			 	 	 		 		 	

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

import numpy as np


class BagLearner(object):

    def __init__(self, learner, kwargs, bags, boost, verbose=False):
        """
        Constructor method
        """
        self.verbose = verbose
        self.learners = []
        for i in range(0, bags):
            self.learners.append(learner(**kwargs))
        self.boost = boost

    def author(self):
        """
        :return: The GT username of the student
        :rtype: str
        """
        return "dliu449"

    def study_group(self):
        """
        :A comma separated string of GT_Name of each member of your study group
        :rtype: str
        """
        return "dliu449"

    def add_evidence(self, data_x, data_y):
        """
        Add training data to learner

        :param data_x: A set of feature values used to train the learner
        :type data_x: numpy.ndarray
        :param data_y: The value we are attempting to predict given the X data
        :type data_y: numpy.ndarray
        """
        ROWS = data_x.shape[0]
        for learner in self.learners:
            indxs = np.random.choice(ROWS, size=ROWS, replace=False)

            X_train = data_x[indxs]
            Y_train = data_y[indxs]

            learner.add_evidence(X_train, Y_train)

    def query(self, points):
        """
        Estimate a set of test points given the model we built.

        :param points: A numpy array with each row corresponding to a specific query.
        :type points: numpy.ndarray
        :return: The predicted result of the input data according to the trained model
        :rtype: numpy.ndarray
        """
        res = np.empty((len(self.learners), points.shape[0]))
        for i, learner in enumerate(self.learners):
            res[i] = learner.query(points)
        return np.mean(res, axis=0)



if __name__ == "__main__":
    print("the secret clue is 'zzyzx'")
