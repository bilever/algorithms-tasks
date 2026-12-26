import random
import time
import matplotlib.pyplot as plt


def do_insertion(nums):
    res = list(nums)
    for idx in range(1, len(res)):
        current = res[idx]
        pos = idx - 1
        while pos >= 0 and res[pos] > current:
            res[pos + 1] = res[pos]
            pos -= 1
        res[pos + 1] = current
    return res


def do_merge(nums):
    length = len(nums)
    buf_a = list(nums)
    buf_b = [0] * length
    step = 1

    while step < length:
        for left in range(0, length, step * 2):
            mid = min(left + step, length)
            right = min(left + step * 2, length)
            p1, p2, out = left, mid, left

            while p1 < mid and p2 < right:
                if buf_a[p1] <= buf_a[p2]:
                    buf_b[out] = buf_a[p1]
                    p1 += 1
                else:
                    buf_b[out] = buf_a[p2]
                    p2 += 1
                out += 1

            while p1 < mid:
                buf_b[out] = buf_a[p1]
                p1 += 1
                out += 1

            while p2 < right:
                buf_b[out] = buf_a[p2]
                p2 += 1
                out += 1

        buf_a, buf_b = buf_b, buf_a
        step *= 2

    return buf_a


def do_quick(nums):
    if len(nums) <= 1:
        return nums
    pivot = random.choice(nums)
    smaller, same, larger = [], [], []
    for val in nums:
        if val < pivot:
            smaller.append(val)
        elif val > pivot:
            larger.append(val)
        else:
            same.append(val)
    return do_quick(smaller) + same + do_quick(larger)


def builtin_sort(nums):
    return sorted(nums)


METHODS = {
    "Insertion": do_insertion,
    "Merge": do_merge,
    "Quick": do_quick,
    "Built-in": builtin_sort,
}

INPUT_SIZES = [500, 5000, 50000]
DATA_MODES = ["sorted", "reversed", "random"]
MAX_INSERTION_SIZE = 5000


def generate_list(mode, size):
    items = list(range(size))
    if mode == "reversed":
        items = items[::-1]
    elif mode == "random":
        random.shuffle(items)
    return items


def run_timer(fn, arr, trials):
    min_time = float("inf")
    output = None
    for _ in range(trials):
        start = time.perf_counter()
        output = fn(arr)
        elapsed = time.perf_counter() - start
        if elapsed < min_time:
            min_time = elapsed
    assert output == sorted(arr), f"Error in {fn.__name__}"
    return min_time


def run_benchmark():
    random.seed(99)
    timings = {m: {algo: [] for algo in METHODS} for m in DATA_MODES}

    for mode in DATA_MODES:
        for size in INPUT_SIZES:
            sample = generate_list(mode, size)
            trials = 3 if size <= 5000 else 1
            for algo_name, fn in METHODS.items():
                if algo_name == "Insertion" and size > MAX_INSERTION_SIZE:
                    timings[mode][algo_name].append(None)
                    continue
                sec = run_timer(fn, sample, trials)
                timings[mode][algo_name].append(sec)
                print(f"[{mode:8}] N={size:<6} | {algo_name:10} -> {sec:.5f}s")

    fig, subplots = plt.subplots(1, 3, figsize=(15, 4.5), sharey=True)
    for ax, mode in zip(subplots, DATA_MODES):
        for algo_name in METHODS:
            x_vals = [s for s, t in zip(INPUT_SIZES, timings[mode][algo_name]) if t is not None]
            y_vals = [t for t in timings[mode][algo_name] if t is not None]
            ax.plot(x_vals, y_vals, marker="s", label=algo_name)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(f"Input: {mode}")
        ax.set_xlabel("Array Size (N)")
        ax.grid(True, which="both", linestyle="--", alpha=0.4)

    subplots[0].set_ylabel("Execution Time (s)")
    subplots[0].legend()
    fig.suptitle("Sorting Algorithms Performance")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    run_benchmark()
