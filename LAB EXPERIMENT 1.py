

import numpy as np

student_scores = np.array([
    [85, 90, 80, 75],
    [90, 85, 88, 80],
    [78, 92, 85, 88],
    [95, 89, 90, 85]
])

avg = np.mean(student_scores, axis=0)

subjects = ["Math", "Science", "English", "History"]

for i in range(4):
    print(subjects[i], "Average:", avg[i])

highest = np.argmax(avg)

print("Highest Average Subject:", subjects[highest])
print("Highest Average Marks:", avg[highest])
