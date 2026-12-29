def activity_selection(classes):

    classes.sort(key=lambda x: x[2])

    selected = []

    last_finish = 0

    for name, start, finish in classes:

        if start >= last_finish:
            selected.append((name, start, finish))
            last_finish = finish

    return selected


classes = [
    ("Maths", 9, 10),
    ("English", 9, 11),
    ("Science", 10, 11),
    ("Computer", 11, 12),
    ("Physics", 10, 12),
    ("Chemistry", 12, 1),
    ("Biology", 12, 2)
]

result = activity_selection(classes)

print("Selected Classes:")

for name, start, finish in result:
    print(name, ":", start, "to", finish)

print("\nMaximum Number of Classes:", len(result))