const MinHeap = require('./minHeap');

function dijkstra(graph, startNode) {
  const distances = {};
  const previous = {};
  const pq = new MinHeap();

  for (const vertex in graph) {
    distances[vertex] = Infinity;
    previous[vertex] = null;
  }

  distances[startNode] = 0;
  pq.push({ node: startNode, distance: 0 });

  while (!pq.isEmpty()) {
    const { node: currentNode, distance: currentDist } = pq.pop();

    if (currentDist > distances[currentNode]) continue;

    for (const neighbor in graph[currentNode]) {
      const weight = graph[currentNode][neighbor];
      const newDist = currentDist + weight;

      if (newDist < distances[neighbor]) {
        distances[neighbor] = newDist;
        previous[neighbor] = currentNode;
        pq.push({ node: neighbor, distance: newDist });
      }
    }
  }

  return { distances, previous };
}

function getShortestPath(previous, endNode) {
  const path = [];
  let current = endNode;
  while (current !== null) {
    path.unshift(current);
    current = previous[current];
  }
  return path;
}

// --- Example Graph ---
const graph = {
  A: { B: 4, C: 2 },
  B: { A: 4, C: 5, D: 10 },
  C: { A: 2, B: 5, E: 3 },
  D: { B: 10, E: 4, F: 11 },
  E: { C: 3, D: 4 },
  F: { D: 11 }
};

const start = 'A';
const target = 'F';
const { distances, previous } = dijkstra(graph, start);

console.log(`Shortest distances from ${start}:`, distances);
console.log(`Shortest path from ${start} to ${target}:`, getShortestPath(previous, target).join(' -> '));
console.log(`Total cost:`, distances[target]);