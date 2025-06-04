import numpy as np
import BagLearner as bl
import LinRegLearner as lrl

class InsaneLearner(object):
    def __init__(self, verbose=False):
        self.verbose = verbose
        self.learners = []
        for i in range(20):
            self.learners.append(bl.BagLearner(learner = lrl.LinRegLearner, kwargs = {}, bags = 20, boost = False, verbose = False))

    def author(self):
        return "dliu449"

    def study_group(self):
        return "dliu449"

    def add_evidence(self, data_x, data_y):
        ROWS = data_x.shape[0]
        for learner in self.learners:
            indxs = np.random.choice(ROWS, size=ROWS, replace=False)
            X_train = data_x[indxs]
            Y_train = data_y[indxs]
            learner.add_evidence(X_train, Y_train)

    def query(self, points):
        res = np.empty((len(self.learners), points.shape[0]))
        for i, learner in enumerate(self.learners):
            res[i] = learner.query(points)
        return np.mean(res, axis=0)