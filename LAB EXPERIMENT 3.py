import numpy as np

house_data = np.array([
    [3, 1200, 200000],
    [5, 1800, 300000],
    [6, 2000, 400000],
    [4, 1500, 250000],
    [5, 1900, 350000]
])

filtered = house_data[house_data[:, 0] > 4]

avg = np.mean(filtered[:, 2])

print("Average Sale Price:", avg)
