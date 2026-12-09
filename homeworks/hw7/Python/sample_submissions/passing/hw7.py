import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# Question 1: Kalman Filtering

class TVIKalman:

    def __init__(self, V, W):
        self.V = V
        self.W = W
        self.filter_mean = 0
        self.filter_variance = W + V

    def update(self, yt):
        M = self.filter_mean
        P = self.filter_variance

        K = (P + self.W) / (P + self.W + self.V)

        self.filter_mean = M + K * (yt - M)
        self.filter_variance = (1 - K) * (P + self.W)

    def get_confidence_interval(self):
        sd = np.sqrt(self.filter_variance)

        lower = self.filter_mean - 2 * sd
        upper = self.filter_mean + 2 * sd

        return np.array([lower, upper])


yt = [-1.7037539, -0.5966818, -0.7061919,
      -0.1226606, -0.5431923]

kalman = TVIKalman(0.5, 0.5)

lower = []
upper = []

for y in yt:
    kalman.update(y)
    ci = kalman.get_confidence_interval()

    lower.append(ci[0])
    upper.append(ci[1])

results = pd.DataFrame({
    "yt": yt,
    "lower": lower,
    "upper": upper
})

results.plot()
plt.show()


# Question 2: Linear Regression

class LinearRegression:

    def __init__(self):
        self.intercept = None
        self.slope = None
        self.x = None
        self.y = None

    def fit(self, x, y):
        self.x = np.asarray(x)
        self.y = np.asarray(y)

        xBar = np.mean(self.x)
        yBar = np.mean(self.y)

        self.slope = (
            np.sum((self.x - xBar) * (self.y - yBar)) /
            np.sum((self.x - xBar)**2)
        )

        self.intercept = yBar - self.slope * xBar

    def get_coeffs(self):
        return np.array([self.intercept, self.slope])

    def predict(self, x):
        return self.intercept + self.slope * np.asarray(x)


class LinearRegression2(LinearRegression):

    def fit(self, x, y):
        super().fit(x, y)
        return self

    def visualize(self):
        plt.scatter(self.x, self.y)

        xLine = np.sort(self.x)
        yLine = self.predict(xLine)

        plt.plot(xLine, yLine, color="red")
        plt.xlabel("x")
        plt.ylabel("y")
        plt.show()