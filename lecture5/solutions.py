graph = {1: [2, 3], 2: [1, 4], 3: [1, 4], 4: [2, 3, 5], 5: [4]}

dist = {1: 0}
order = [1]
queue = [1]
while len(queue) > 0:
    x = queue.pop(0)
    for y in graph[x]:
        if y not in dist:
            dist[y] = dist[x] + 1
            order.append(y)
            queue.append(y)

print("BFS order:", order)
print("distances:", dist)

g2 = {1: [2, 3], 2: [4], 3: [4], 4: [5], 5: []}

d = {}
f = {}
time = 0
finished = []

def dfs(x):
    global time
    time += 1
    d[x] = time
    for y in g2[x]:
        if y not in d:
            dfs(y)
    time += 1
    f[x] = time
    finished.append(x)

dfs(1)
for x in [1, 2, 3, 4, 5]:
    print(x, d[x], "/", f[x])

finished.reverse()
print("topological order:", finished)
