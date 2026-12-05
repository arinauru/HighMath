"""
строил бы по заданной выборке доверительный интервал для дисперсии и среднеквадратического
 отклонения двумя способами:
1) согласно выписанным на лекциях соотношениям для границ на основе квантилей распределения "хи-квадрат",
2) по выборке с помощью метода бутстреп (можно использовать собственный программный код с предыдущих заданий).
"""

import numpy as np
from scipy.stats import chi2, bootstrap


def bootci(est, x):
    return np.array(bootstrap((x,), est, method="percentile").confidence_interval)


x = np.array([1, 2, 3, 4, 5])
n = len(x)
est = lambda x: np.var(x, ddof=1)

c1 = (n - 1) * est(x) / chi2.ppf([0.975, 0.025], n - 1)
c2 = bootci(est, x)

print("Хи-квадрат: дисперсия", c1, "СКО", np.sqrt(c1))
print("Бутстреп: дисперсия", c2, "СКО", np.sqrt(c2))
