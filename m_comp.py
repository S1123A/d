comparisons = 0

def merge_sort(arr):
    global comparisons

    if len(arr) > 1:
        mid = len(arr) // 2

        left = arr[:mid]
        right = arr[mid:]

        merge_sort(left)
        merge_sort(right)

        i = j = k = 0

        while i < len(left) and j < len(right):
            comparisons += 1

            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1

            k += 1

        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


arr = [12.5, 4.2, 9.8, 1.5, 15.6,
       7.3, 3.1, 11.4, 6.7, 2.9,
       14.2, 5.5, 8.6, 10.1, 13.3]

print("Original Array:", arr)

merge_sort(arr)

print("Sorted Array:", arr)
print("Number of Comparisons:", comparisons)