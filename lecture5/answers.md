lecture 5 graphs - slides 69 and 70

slide 69 (mcq)
1. B - queue (bfs uses a queue)
2. B - O(V + E)
3. B - there is a cycle (back edge)
4. B - DAG only

slide 70

ex 5 - bfs from 1
graph: 1: 2,3 | 2: 1,4 | 3: 1,4 | 4: 2,3,5 | 5: 4
order: 1, 2, 3, 4, 5
distances: 1 -> 0, 2 -> 1, 3 -> 1, 4 -> 2, 5 -> 3

ex 6 - dfs (start/finish)
graph: 1->2, 1->3, 2->4, 3->4, 4->5
1: 1/10
2: 2/7
3: 8/9
4: 3/6
5: 4/5

ex 7 - topological order
sort by finish time from biggest to smallest: 1, 3, 2, 4, 5

ex 8 - why bfs gives the shortest path
bfs goes level by level. it visits everything at distance 1, then distance 2 and so on. so the first time it reaches a vertex is with the fewest edges.
dfs goes deep first so it can reach a vertex the long way. example: triangle 1-2, 2-3, 1-3, start at 1. dfs goes 1 -> 2 -> 3 (2 edges) but the shortest path from 1 to 3 is 1 edge.

code for 5, 6, 7 is in solutions.py
