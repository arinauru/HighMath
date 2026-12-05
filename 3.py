"""
Оценка интересующего параметра по заданной выборки для плотности распределения, заданной отдельной функцией.
"""

import numpy as np
from scipy.optimize import minimize

def MLE(pdf, x, p0):
    return minimize(lambda p: -np.log(pdf(x, p)).sum(), p0).x

pdf = lambda x, p: np.exp(-(x - p[0])**2 / 2) / np.sqrt(2 * np.pi)

x = np.array([1, 2, 3, 4, 5])

print(MLE(pdf, x, [0]))
