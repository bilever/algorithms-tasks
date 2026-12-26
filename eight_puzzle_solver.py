import heapq


class EightPuzzleSolver:
    DIM = 3
    GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    MOVES = {
        "UP": (-1, 0),
        "DOWN": (1, 0),
        "LEFT": (0, -1),
        "RIGHT": (0, 1),
    }

    def manhattan_distance(self, state):
        total = 0
        for pos, tile in enumerate(state):
            if tile == 0:
                continue
            r1, c1 = pos // self.DIM, pos % self.DIM
            r2, c2 = (tile - 1) // self.DIM, (tile - 1) % self.DIM
            total += abs(r1 - r2) + abs(c1 - c2)
        return total

    def can_solve(self, state):
        flat = [tile for tile in state if tile != 0]
        inversions = sum(
            1
            for i in range(len(flat))
            for j in range(i + 1, len(flat))
            if flat[i] > flat[j]
        )
        return inversions % 2 == 0

    def expand(self, state):
        zero_pos = state.index(0)
        row, col = zero_pos // self.DIM, zero_pos % self.DIM
        result = []

        for action, (dr, dc) in self.MOVES.items():
            nr, nc = row + dr, col + dc
            if 0 <= nr < self.DIM and 0 <= nc < self.DIM:
                target_pos = nr * self.DIM + nc
                updated = list(state)
                updated[zero_pos], updated[target_pos] = updated[target_pos], updated[zero_pos]
                result.append((action, tuple(updated)))

        return result

    def reconstruct_path(self, came_from, current):
        steps = []
        while current in came_from:
            prev_state, action = came_from[current]
            steps.append((action, current))
            current = prev_state
        steps.reverse()
        return steps

    def solve(self, start_state):
        if not self.can_solve(start_state):
            return None

        open_set = [(self.manhattan_distance(start_state), 0, start_state)]
        g_cost = {start_state: 0}
        came_from = {}

        while open_set:
            _, current_g, current = heapq.heappop(open_set)

            if current == self.GOAL:
                return self.reconstruct_path(came_from, current)

            if current_g > g_cost[current]:
                continue

            for action, neighbor in self.expand(current):
                tentative_g = current_g + 1
                if tentative_g < g_cost.get(neighbor, float("inf")):
                    g_cost[neighbor] = tentative_g
                    came_from[neighbor] = (current, action)
                    priority = tentative_g + self.manhattan_distance(neighbor)
                    heapq.heappush(open_set, (priority, tentative_g, neighbor))

        return None


def render_grid(state, dim=3):
    for i in range(0, dim * dim, dim):
        row = state[i : i + dim]
        print(" ".join(str(cell) if cell != 0 else "_" for cell in row))
    print()


def main():
    raw_input = input("Enter 9 space-separated numbers (0 for blank): ").split()
    try:
        initial_state = tuple(int(num) for num in raw_input)
    except ValueError:
        initial_state = ()

    if sorted(initial_state) != list(range(9)):
        print("Invalid input. Please enter each number from 0 to 8 exactly once.")
        return

    solver = EightPuzzleSolver()
    solution = solver.solve(initial_state)

    if solution is None:
        print("This puzzle configuration is unsolvable.")
        return

    print("\nInitial State:")
    render_grid(initial_state)

    for step_num, (action, board_state) in enumerate(solution, start=1):
        print(f"Step {step_num}: {action}")
        render_grid(board_state)

    print(f"Solved in {len(solution)} moves.")


if __name__ == "__main__":
    main()
