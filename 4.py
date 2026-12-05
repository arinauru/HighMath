import numpy as np
from scipy.stats import skew, kurtosis

x = np.array([1, 2, 3, 4, 5])

print("Мат. ожидание и медиана:", x.mean(), np.median(x))
print("Смещённые дисперсия и СКО:", x.var(), x.std())
print("Исправленные дисперсия и СКО:", x.var(ddof=1), x.std(ddof=1))
print("Асимметрия и эксцесс:", skew(x, bias=False), kurtosis(x, bias=False))