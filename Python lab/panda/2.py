import numpy as np

arr = np.array([1, 2, 2, 3, 4, 4, 4, 5])

print("Max:", np.max(arr))
print("Min:", np.min(arr))
print("Argmax:", np.argmax(arr))
print("Argmin:", np.argmin(arr))
print("Repr:", np.array_repr(arr))
print("Count of 4:", np.count_nonzero(arr == 4))
print("Bincount:", np.bincount(arr))
print("Unique:", np.unique(arr))
