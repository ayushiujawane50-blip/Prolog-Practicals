from sklearn.metrics import precision_score
from sklearn.metrics import recall_score, f1_score

income = [25000, 50000, 30000, 60000, 45000]

actual = [0, 1, 0, 1, 1]

predicted = []

for i in income:
    if i >= 40000:
        predicted.append(1)
    else:
        predicted.append(0)

print("Predictions:", predicted)

print("Precision:",
      precision_score(actual, predicted))

print("Recall:",
      recall_score(actual, predicted))

print("F1 Score:",
      f1_score(actual, predicted))
