"""
Phase 7: Sorting Algorithms - Examples
==================================
Run this file to see all examples in action:
    python examples.py
"""

def bubble_sort(arr):
    n = len(arr)
    # Traverse through all array elements
    for i in range(n):
        swapped = False
        # Last i elements are already in place
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        # If no two elements were swapped by inner loop, then break
        if not swapped:
            break
    return arr

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[min_idx] > arr[j]:
                min_idx = j
        # Swap the found minimum element with the first element
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Move elements of arr[0..i-1], that are greater than key,
        # to one position ahead of their current position
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0

        # Copy data to temp arrays L[] and R[]
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        # Checking if any element was left
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
    return arr

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[len(arr) // 2]
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]
        return quick_sort(left) + middle + quick_sort(right)

print("=== Example 1: Basic Sorting Algorithms ===")
test_arr = [64, 34, 25, 12, 22, 11, 90]

print("Original:", test_arr.copy())
print("Bubble Sort:", bubble_sort(test_arr.copy()))
print("Selection Sort:", selection_sort(test_arr.copy()))
print("Insertion Sort:", insertion_sort(test_arr.copy()))
print("Merge Sort:", merge_sort(test_arr.copy()))
print("Quick Sort:", quick_sort(test_arr.copy()))

print("\n=== Example 2: Python's Built-in Sort with Custom Keys ===")
students = [
    {'name': 'Rahul', 'age': 20, 'grade': 85},
    {'name': 'Priya', 'age': 22, 'grade': 90},
    {'name': 'Amit', 'age': 20, 'grade': 95},
    {'name': 'Neha', 'age': 21, 'grade': 85}
]

# Sort by age
sorted_by_age = sorted(students, key=lambda x: x['age'])
print("Sorted by Age:", [s['name'] for s in sorted_by_age])

# Sort by grade (descending), then by age (ascending)
sorted_multi = sorted(students, key=lambda x: (-x['grade'], x['age']))
print("Sorted by Grade(desc), Age(asc):", [s['name'] for s in sorted_multi])
