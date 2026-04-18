import heapq

def dijkstra(n, graph, processing_delay, source):
    dist = [float('inf')] * (n+1)
    dist[source] = 0

    pq = [(0, source)]

    while pq:
        curr_time, u = heapq.heappop(pq)

        if curr_time > dist[u]:
            continue
        for v, transmission in graph[u]:
            new_time = curr_time + transmission + processing_delay[v-1]
            if  new_time < dist[v]:
                dist[v] = new_time
                heapq.heappush(pq, (new_time, v))
    return dist

n, m = map(int, input ("Enter the number of satellites and links: ").split())

processing_delay = list(map(int, input("Enter the processing delays: ").split()))

graph = [[]for i in range(n+1)]
print("Enter links (u v transmission delay):")
for _ in range(m):
    u, v, t = map(int, input().split()) 
    graph[u].append((v,t))
    graph[v].append((u,t))
source = int(input("Enter the Source Satellite: "))

dist = dijkstra(n, graph, processing_delay, source)

print("Minimal Signal Arrival time")
for i in range(1, n+1):
    if dist[i] == float('inf'):
        print( -1, end ="")
    else:
        print(dist[i], end=" ")