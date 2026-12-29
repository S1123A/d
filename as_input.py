def activity_selection(start, finish):

    activities = list(zip(start, finish))

    activities.sort(key=lambda x: x[1])

    selected = []

    last_finish = 0

    for s, f in activities:

        if s >= last_finish:
            selected.append((s, f))
            last_finish = f

    return selected


n = int(input("Enter number of activities: "))

start = []
finish = []

for i in range(n):
    s = int(input("Enter start time: "))
    f = int(input("Enter finish time: "))

    start.append(s)
    finish.append(f)

result = activity_selection(start, finish)

print("\nSelected Activities:")

for activity in result:
    print(activity)

print("Maximum Number of Activities:", len(result))