import random

def quick_sort(arr, low, high):

    if low < high:

        pivot = arr[high]
        i = low - 1

        print("Pivot Element:", pivot)

        for j in range(low, high):

            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]

        pi = i + 1

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)


arr = random.sample(range(1, 100), 20)

print("Original List:", arr)

quick_sort(arr, 0, len(arr) - 1)

print("Sorted List:", arr)