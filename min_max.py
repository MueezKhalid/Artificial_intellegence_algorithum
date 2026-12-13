import numpy as np

a = np.array([4, 9, 1, 7, 3])

print(a.min())
print(a.max())
print(np.min(a))
print(np.max(a))

m = np.array([[1, 5, 3],
              [8, 2, 6]])

print(m.min())
print(m.max())
print(m.min(axis=0))
print(m.max(axis=0))
print(m.min(axis=1))
print(m.max(axis=1))

nums = [4, 9, 1, 7, 3]
print(min(nums))
print(max(nums))

def find_min_max(data):
    smallest = data[0]
    largest = data[0]
    for x in data:
        if x < smallest:
            smallest = x
        if x > largest:
            largest = x
    return smallest, largest

lo, hi = find_min_max(nums)
print(lo, hi)