import heapq


def count_needed_rooms(schedule):
    if not schedule:
        return 0

    ordered = sorted(schedule, key=lambda slot: slot[0])
    end_times = []

    for start_t, end_t in ordered:
        if end_times and end_times[0] <= start_t:
            heapq.heapreplace(end_times, end_t)
        else:
            heapq.heappush(end_times, end_t)

    return len(end_times)


sessions = [[2, 15], [4, 9], [10, 14], [12, 20]]
print(count_needed_rooms(sessions))
