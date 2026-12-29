def quick_sort(arr, low, high):

    if low < high:

        pivot = arr[high]
        i = low - 1

        for j in range(low, high):

            if arr[j].lower() <= pivot.lower():
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]

        pi = i + 1

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)


s = "PYTHONPROGRAM"

arr = list(s)

print("Original String:", s)

quick_sort(arr, 0, len(arr) - 1)

sorted_string = "".join(arr)

print("Alphabetical Order:", sorted_string)