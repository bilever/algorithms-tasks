from collections import deque


def check_bipartite(adj_list):
    total_nodes = len(adj_list)
    node_color = [0] * total_nodes  # 0: unvisited, 1 and -1: two groups

    for start in range(total_nodes):
        if node_color[start] != 0:
            continue

        q = deque([start])
        node_color[start] = 1

        while q:
            curr = q.popleft()
            for nxt in adj_list[curr]:
                if node_color[nxt] == 0:
                    node_color[nxt] = -node_color[curr]
                    q.append(nxt)
                elif node_color[nxt] == node_color[curr]:
                    return False

    return True


sample_graph = [
    [1, 2],
    [0, 3],
    [0, 3],
    [1, 2, 4],
    [3]
]

print(check_bipartite(sample_graph))
