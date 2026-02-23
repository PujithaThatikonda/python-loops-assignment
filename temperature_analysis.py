import numpy as np
import time
#Task-1 : Create an Array and Basic Math
temps_celsius=np.array([22,25,28,24,26])
temps_fahrenheit=temps_celsius*1.8+32
average=temps_fahrenheit.mean()
print(f"Celsius: {temps_celsius}")
print(f"Fahrenheit: {temps_fahrenheit}")
print(f"Average Fahrenheit: {average}\n")

#Task-2: Array Shape and Statistics
array=np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])
print(np.shape(array))
print(f"Highest score: {np.size(array)}")
print(f"Highest score: {np.max(array)}")
print(f"Lowest score: {np.min(array)}")
print(f"Range: {max(array)-min(array)}\n")

#Task-3: Performance Comparison
np_array = np.arange(1, 50001)
py_list = list(range(1, 50001))

# Measure NumPy time
start_np = time.time()
np_sum = np.sum(np_array)
end_np = time.time()

# Measure Python time
start_py = time.time()
py_sum = sum(py_list)
end_py = time.time()

np_time = end_np - start_np
py_time = end_py - start_py
print("NumPy sum:", np_sum)
print("Python sum:", py_sum)
print("NumPy time:", format(np_time, ".4f"), "seconds")
print("Python time:", format(py_time, ".5f"), "seconds")
if np_time > 0:
    faster = py_time / np_time
    print("NumPy is", round(faster, 1), "x faster")






