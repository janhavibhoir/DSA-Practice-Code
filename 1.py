def find_max_min(arr):
    maximum = arr[0]
    minimum = arr[0]
    for num in arr:
        if num > maximum:
            maximum = num
        if num < minimum:
            minimum = num
    return maximum, minimum

arr = [4, 7, 1, 9, 0, 5]
max_val, min_val = find_max_min(arr)
print(f"Maximum: {max_val}, Minimum: {min_val}")
