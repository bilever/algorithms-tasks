import heapq

GRID_DIM = 3
TARGET_BOARD = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def calc_heuristic(board):
    dist = 0
    for idx, val in enumerate(board):
        if val != 0:
            cur_r, cur_c = idx // GRID_DIM, idx % GRID_DIM
            goal_r, goal_c = (val - 1) // GRID_DIM, (val - 1) % GRID_DIM
            dist += abs(cur_r - goal_r) + abs(cur_c - goal_c)
    return dist


def get_next_states(board):
    blank = board.index(0)
    row, col = blank // GRID_DIM, blank % GRID_DIM
    directions = [(-1, 0, "Up"), (1, 0, "Down"), (0, -1, "Left"), (0, 1, "Right")]

    for dr, dc, label in directions:
        nr, nc = row + dr, col + dc
        if 0 <= nr < GRID_DIM and 0 <= nc < GRID_DIM:
            swap_idx = nr * GRID_DIM + nc
            temp = list(board)
            temp[blank], temp[swap_idx] = temp[swap_idx], temp[blank]
            yield tuple(temp), label


def is_solvable(board):
    nums = [x for x in board if x != 0]
    inv_count = 0
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] > nums[j]:
                inv_count += 1
    return inv_count % 2 == 0


def solve_puzzle(initial):
    if not is_solvable(initial):
        return None

    pq = [(calc_heuristic(initial), 0, initial, [])]
    visited_g = {initial: 0}

    while pq:
        _, steps, curr, history = heapq.heappop(pq)
        if curr == TARGET_BOARD:
            return history
        if steps > visited_g[curr]:
            continue

        for nxt_board, direction in get_next_states(curr):
            next_g = steps + 1
            if next_g < visited_g.get(nxt_board, float("inf")):
                visited_g[nxt_board] = next_g
                f_score = next_g + calc_heuristic(nxt_board)
                heapq.heappush(pq, (f_score, next_g, nxt_board, history + [(direction, nxt_board)]))


def print_board(board):
    for r in range(GRID_DIM):
        row_items = board[r * GRID_DIM:(r + 1) * GRID_DIM]
        print(" ".join(str(x) if x != 0 else "." for x in row_items))
    print("-" * 5)


if __name__ == "__main__":
    raw = input("اكتب 9 أرقام مفصولين بمسافة (0 للمربع الفاضي): ").split()
    try:
        start_board = tuple(int(x) for x in raw)
    except ValueError:
        start_board = ()

    if sorted(start_board) != list(range(9)):
        print("إدخال غير صحيح: لازم أرقام من 0 لـ 8 بدون تكرار")
    else:
        path = solve_puzzle(start_board)
        if path is None:
            print("الترتيب ده غير قابل للحل")
        else:
            print("\nالبداية:")
            print_board(start_board)
            for step_dir, state in path:
                print(f"الحركة: {step_dir}")
                print_board(state)
            print(f"إجمالي الخطوات: {len(path)}")