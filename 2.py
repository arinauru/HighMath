""""
Построить ядерную оценку плотности (KDE) для заданной выборки.
"""

import numpy as np, matplotlib.pyplot as plt
from scipy.stats import gaussian_kde

x = np.array([1, 2, 2.5, 3, 4, 4.2, 5])
t = np.linspace(x.min() - 2, x.max() + 2, 500)
plt.plot(t, gaussian_kde(x)(t))
plt.grid()
plt.show()
