from sklearn.tree import DecisionTreeRegressor

class DTLearner:
    def __init__(self, leaf_size=1, verbose=False):
        self.leaf_size = leaf_size
        self.model = DecisionTreeRegressor(
            min_samples_leaf=leaf_size,  # Equivalent to leaf_size
            random_state=42  # For reproducibility
        )

    def add_evidence(self, X, y):
        """Train the model (matches original DTLearner interface)"""
        self.model.fit(X, y)

    def query(self, X):
        """Make predictions (matches original DTLearner interface)"""
        return self.model.predict(X)


if __name__ == "__main__":
    print("the secret clue is 'zzyzx'")