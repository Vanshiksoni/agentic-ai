# Issue: High technical debt, undocumented magic numbers, dead code.

def inefficient_sort(data):
    # Issue: Implementing bubble sort (O(N^2)) instead of Timsort (python's built-in sorted()).
    # Scalability concern if list size increases.
    n = len(data)
    arr = list(data)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j]['value'] > arr[j+1]['value']:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def calculate_hash(val):
    # Dead code and unused function.
    magic_number = 42 # Technical debt: Magic number
    res = 0
    for char in val:
        res += ord(char) * magic_number
    return res
