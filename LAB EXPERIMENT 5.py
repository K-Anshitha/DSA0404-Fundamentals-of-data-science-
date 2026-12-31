import numpy as np

fuel_efficiency = np.array([25, 30, 35, 40, 45])

avg = np.mean(fuel_efficiency)

improvement = ((30 - 25) / 25) * 100

print("Average Fuel Efficiency:", avg)
print("Percentage Improvement:", improvement, "%")

