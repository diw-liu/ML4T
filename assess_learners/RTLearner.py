""""""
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


class RTLearner(object):

    def __init__(self, leaf_size, verbose=False):
        """
        Constructor method
        """
        self.leaf_size = leaf_size
        self.verbose = verbose
        self.RT_tree = None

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
        combined = np.column_stack((data_x, data_y))
        self.RT_tree = self.build_tree(combined)

    def query(self, points):
        """
        Estimate a set of test points given the model we built.

        :param points: A numpy array with each row corresponding to a specific query.
        :type points: numpy.ndarray
        :return: The predicted result of the input data according to the trained model
        :rtype: numpy.ndarray
        """
        res = np.empty(points.shape[0])
        for i, point in enumerate(points):
            ind = 0
            while ind < self.RT_tree.shape[0]:
                factor, value, left, right = self.RT_tree[ind]
                if factor == -1 and left == -1 and right == -1:
                    res[i] = value
                    break
                if point[int(factor)] <= value:
                    ind += int(left)
                else:
                    ind += int(right)

        if self.verbose: print(res)
        return res

    def build_tree(self, data):
        if data.shape[0] <= self.leaf_size or len(np.unique(data[:, -1])) == 1:
            return np.array([[-1, np.mean(data[:, -1]), -1, -1]])
        else:
            indx = np.random.randint(data.shape[1] - 1)
            if self.verbose: print(indx)
            splitVal = np.median(data[:, indx])

            left_mask = data[:, indx] <= splitVal
            right_mask = data[:, indx] > splitVal

            if np.sum(left_mask) == 0 or np.sum(right_mask) == 0:
                return np.array([[-1, np.mean(data[:, -1]), -1, -1]])

            left_tree = self.build_tree(data[left_mask])
            right_tree = self.build_tree(data[right_mask])
            root = np.array([indx, splitVal, 1, left_tree.shape[0] + 1])
            return np.vstack((root, left_tree, right_tree))


if __name__ == "__main__":
    print("the secret clue is 'zzyzx'")
