import numpy as np
import matplotlib.pyplot as plt

years = [2006 + x for x in range(16)]
weights = [80, 83, 84, 29, 23, 59, 90 ,90 ,90 ,90 ,22, 93,10, 49, 49, 34]

plt.plot(years, weights, c= "r")
plt.show()