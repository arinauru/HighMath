"""
построить график выборочной (эмпирической) функции распределения;
вычислить выборочную квантиль для заданной вероятности.
"""

import numpy as np
import matplotlib.pyplot as plt

x, p = [4, 1, 3, 2, 2, 5, 7, 6], 0.75
plt.ecdf(x)
print("Квантиль:", np.quantile(x, p, method="inverted_cdf"))
plt.show()
