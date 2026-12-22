from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

X = [[1], [2], [3], [4], [5],
     [6], [7], [8], [9], [10]]

y = [0, 0, 0, 1, 1, 0, 1, 1, 1, 1]

for depth in [1, 2, 5]:
    model = DecisionTreeClassifier(
        max_depth=depth, random_state=42)

    model.fit(X[:8], y[:8])

    train = model.predict(X[:8])
    test = model.predict(X[8:])

    print("Depth:", depth)
    print("Training Accuracy:",
          accuracy_score(y[:8], train))
    print("Testing Accuracy:",
          accuracy_score(y[8:], test))
