def quick_sort(arr, low, high):

    if low < high:

        pivot = arr[high]
        i = low - 1

        for j in range(low, high):

            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]

        pi = i + 1

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)


prices = [450, 120, 999, 250, 1500, 300, 750, 180]

print("Original Product Prices:", prices)

quick_sort(prices, 0, len(prices) - 1)

print("Sorted Product Prices:", prices)