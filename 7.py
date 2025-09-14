def binary_search(arr, target):
    arr.sort()  # make sure array is sorted
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right)//2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

arr = [3, 5, 1, 8, 4]
print(binary_search(arr, 8))  # 4 (after sorting index)
