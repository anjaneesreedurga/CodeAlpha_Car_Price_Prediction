import matplotlib.pyplot as plt

models = ["Linear Regression",
          "Decision Tree",
          "Random Forest"]

scores = [0.8489, 0.9526, 0.9678]

plt.bar(models, scores)

plt.title("Model Comparison")

plt.ylabel("R2 Score")

plt.show()