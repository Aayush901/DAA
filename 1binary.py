import time

# ---------------- Linear Search Iterative ----------------
def linear_search_iterative(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1

# ---------------- Linear Search Recursive ----------------
def linear_search_recursive(arr, key, index=0):
    if index >= len(arr):
        return -1
    if arr[index] == key:
        return index
    return linear_search_recursive(arr, key, index + 1)

# ---------------- Binary Search Iterative ----------------
def binary_search_iterative(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1

# ---------------- Binary Search Recursive ----------------
def binary_search_recursive(arr, low, high, key):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif arr[mid] < key:
        return binary_search_recursive(arr, mid + 1, high, key)
    else:
        return binary_search_recursive(arr, low, mid - 1, key)

# ---------------- Main Program ----------------
arr = [10, 20, 30, 40, 50, 60, 70]
key = 50

# Time Analysis
start = time.time()
print("Linear Iterative:", linear_search_iterative(arr, key))
print("Time:", time.time() - start)

start = time.time()
print("Linear Recursive:", linear_search_recursive(arr, key))
print("Time:", time.time() - start)

start = time.time()
print("Binary Iterative:", binary_search_iterative(arr, key))
print("Time:", time.time() - start)

start = time.time()
print("Binary Recursive:", binary_search_recursive(arr, 0, len(arr)-1, key))
print("Time:", time.time() - start)