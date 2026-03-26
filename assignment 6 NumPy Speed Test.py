import time
import numpy as np
size = 1_000_000
py_list = list(range(size))
start = time.time()
py_result = [x * 2 for x in py_list]
end = time.time()
python_time = end - start
np_array = np.arange(size)
start = time.time()
np_result = np_array * 2
end = time.time()
numpy_time = end - start
print("Python list time:", python_time)
print("NumPy array time:", numpy_time)


Observations:
1. NumPy arrays are much faster than Python lists for large data operations.
2. NumPy uses optimized C-based implementation, making computations efficient.
3. Python lists take more time because operations are performed element by element.
