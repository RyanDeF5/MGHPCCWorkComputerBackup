import numpy as np

l1 = np.random.binomial(100, p=0.8, size=(2, 10))

probPer = 0

for i in range(l1.shape[1]):
    prob = (l1[0, i] + l1[1, i])
    probPer = probPer + prob

print(prob)

