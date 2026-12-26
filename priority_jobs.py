class TaskHeap:
    def __init__(self):
        self._data = []

    def empty(self):
        return len(self._data) == 0

    def push_task(self, level, title):
        self._data.append((level, title))
        self._bubble_up(len(self._data) - 1)

    def pop_highest(self):
        if self.empty():
            raise IndexError("Cannot pop from an empty TaskHeap")
        highest = self._data[0]
        tail = self._data.pop()
        if self._data:
            self._data[0] = tail
            self._bubble_down(0)
        return highest

    def _bubble_up(self, idx):
        while idx > 0:
            parent_idx = (idx - 1) // 2
            if self._data[idx][0] > self._data[parent_idx][0]:
                self._data[idx], self._data[parent_idx] = self._data[parent_idx], self._data[idx]
                idx = parent_idx
            else:
                break

    def _bubble_down(self, idx):
        size = len(self._data)
        while True:
            l_child = 2 * idx + 1
            r_child = 2 * idx + 2
            max_idx = idx

            if l_child < size and self._data[l_child][0] > self._data[max_idx][0]:
                max_idx = l_child
            if r_child < size and self._data[r_child][0] > self._data[max_idx][0]:
                max_idx = r_child

            if max_idx == idx:
                break
            self._data[idx], self._data[max_idx] = self._data[max_idx], self._data[idx]
            idx = max_idx


def run_scheduler():
    queue = TaskHeap()

    jobs = [
        (4, "Save cache"),
        (12, "System alert"),
        (6, "Render frame"),
        (9, "Network sync"),
        (2, "Cleanup temp"),
    ]

    for level, title in jobs:
        queue.push_task(level, title)
        print(f"[ADD] priority={level:<3} | {title}")

    print("-" * 35)
    while not queue.empty():
        level, title = queue.pop_highest()
        print(f"[RUN] priority={level:<3} | {title}")


if __name__ == "__main__":
    run_scheduler()
