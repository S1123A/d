def merge_sort(names):

    if len(names) > 1:

        mid = len(names) // 2

        left = names[:mid]
        right = names[mid:]

        merge_sort(left)
        merge_sort(right)

        i = j = k = 0

        while i < len(left) and j < len(right):

            if left[i].lower() <= right[j].lower():
                names[k] = left[i]
                i += 1
            else:
                names[k] = right[j]
                j += 1

            k += 1

        while i < len(left):
            names[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            names[k] = right[j]
            j += 1
            k += 1


names = ["Rahul", "Amit", "Priya", "Karan", "Neha"]

print("Original Names:", names)

merge_sort(names)

print("Alphabetical Order:", names)