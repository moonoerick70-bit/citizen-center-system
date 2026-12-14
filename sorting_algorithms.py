def bubble_sort(items, key):
    arr = items[:]
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if key(arr[j]) > key(arr[j + 1]):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

def merge_sort(items, key):
    if len(items) <= 1:
        return items[:]
    mid = len(items) // 2
    left, right = merge_sort(items[:mid], key), merge_sort(items[mid:], key)
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:]); result.extend(right[j:])
    return result

def quick_sort(items, key):
    if len(items) <= 1:
        return items[:]
    pivot = key(items[len(items) // 2])
    lower = [x for x in items if key(x) < pivot]
    equal = [x for x in items if key(x) == pivot]
    upper = [x for x in items if key(x) > pivot]
    return quick_sort(lower, key) + equal + quick_sort(upper, key)
