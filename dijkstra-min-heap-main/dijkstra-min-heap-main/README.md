# Dijkstra's Shortest Path Algorithm (with Custom Min-Heap)

A clean, dependency-free JavaScript implementation of **Dijkstra's Algorithm** powered by a custom-built **Binary Min-Heap (Priority Queue)** from scratch.

## Overview
Dijkstra's algorithm finds the shortest paths between nodes in a weighted graph with non-negative edge weights ($w \ge 0$). By utilizing a Min-Heap instead of a linear array scan, the algorithm extracts the minimum-distance vertex in $O(\log V)$ time.

## Complexity
- **Time Complexity:** $O((V + E) \log V)$
- **Space Complexity:** $O(V + E)$

## Project Structure
- `minHeap.js` — Custom Binary Min-Heap implementation (`push`, `pop`, `bubbleUp`, `sinkDown`).
- `dijkstra.js` — Graph representation, Dijkstra's shortest path calculation, path reconstruction, and sample execution.

## How to Run
Make sure you have [Node.js](https://nodejs.org/) installed, then run:

```bash
node dijkstra.js