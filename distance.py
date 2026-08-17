graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('A', 4), ('C', 1), ('D', 5)],
    'C': [('A', 2), ('B', 1), ('D', 8)],
    'D': [('B', 5), ('C', 8), ('E', 2)],
    'E': [('D', 2)]
}
import heapq

def min_dist(graph,start,end):
    INF = 1000000000
    dist = {city: INF for city in graph}
    dist[start] = 0
    heap = [(start,0)]
    while heap:
        curcity,curdist = heapq.heappop(heap)
        if curdist>dist[curcity]:
            continue
        else:
            for nbor,dis in graph[curcity]:
                newdis = curdist + dis
                if newdis<dist[nbor]:
                    dist[nbor] = newdis
                    heapq.heappush(heap,(nbor,newdis))
    return dist[end]

print(min_dist(graph,'A','D'))