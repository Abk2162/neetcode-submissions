class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = defaultdict(list)
        for from_, to, price in flights:
            adj[from_].append((to, price))
        dist = [float("inf")] * n
        dist[src] = 0
        count = 0
        curMin = float("inf")
        q = deque()
        q.append((src, 0))
        while q and count <= k:
            count += 1
            for _ in range(len(q)):
                airport, cost = q.popleft()
                if airport == dst:
                    curMin = min(curMin, cost)
                for nei, price in adj[airport]:
                    if cost + price < dist[nei]:
                        dist[nei] = cost+price
                        q.append((nei, cost+price))
        
        return -1 if dist[dst] == float("inf") else dist[dst]

