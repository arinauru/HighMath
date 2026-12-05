"""
Построить бы по заданной выборке методом бутстреп доверительный интервал для оценки,
вычисляемой по отдельной заданной процедуре.
"""

import numpy as np
from scipy.stats import bootstrap

def bootci(est, x):
    return np.array(bootstrap((x,), est, method="percentile").confidence_interval)

est = np.mean
x = np.array([1, 2, 3, 4, 5])
cint = bootci(est, x)
print(cint)