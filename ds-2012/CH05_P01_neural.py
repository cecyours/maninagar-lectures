import numpy as np

w = np.array([1.0, 0.0])
b = -1.5

tickets = [
    ([2.0, 1.0], 1),
    ([1.0, 3.0], 0),
    ([1.0, 0.0], 0)
]

for x, label in tickets:
    z = float(np.dot(w, x) + b)

    step = 1 if z >= 0 else 0
    print(x, " => ", label, " : ", step)