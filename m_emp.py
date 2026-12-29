def merge_sort(emp):

    if len(emp) > 1:

        mid = len(emp) // 2

        left = emp[:mid]
        right = emp[mid:]

        merge_sort(left)
        merge_sort(right)

        i = j = k = 0

        while i < len(left) and j < len(right):

            if left[i][2] <= right[j][2]:
                emp[k] = left[i]
                i += 1
            else:
                emp[k] = right[j]
                j += 1

            k += 1

        while i < len(left):
            emp[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            emp[k] = right[j]
            j += 1
            k += 1


emp = [
    (101, "Rahul", 30000),
    (102, "Amit", 25000),
    (103, "Priya", 45000),
    (104, "Neha", 20000),
    (105, "Karan", 35000)
]

print("Employee Records Before Sorting:")

for e in emp:
    print(e)

merge_sort(emp)

print("\nEmployee Records After Sorting by Salary:")

for e in emp:
    print(e)