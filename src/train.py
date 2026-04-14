"""
Training utilities
"""

from sklearn.ensemble import RandomForestClassifier
import joblib


def train(X, y):
    clf = RandomForestClassifier()
    clf.fit(X, y)
    return clf


if __name__ == "__main__":
    print("Run training from the notebook or a CLI wrapper")
