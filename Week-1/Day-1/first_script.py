# Week 1 - Day 1
# Python and NumPy Fundamentals
# Author: Priyanka

import numpy as np

# Variables and data types
name = "Priyanka"
week = 1
is_learning = True

print("Name:", name)
print("Week:", week)
print("Learning Status:", is_learning)

# Creating a NumPy array
marks = np.array([75, 80, 85, 90, 95])

print("Marks:", marks)
print("Shape:", marks.shape)
print("Mean:", np.mean(marks))
print("Standard Deviation:", np.std(marks))

# Broadcasting
print("Updated Marks:", marks + 5)

# Control flow
average = np.mean(marks)

if average >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")