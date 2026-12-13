class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = defaultdict(list)
        for u, v, w in times:
            edges[u].append((v, w))

        times = [float('inf') for _ in range(n + 1)]
        times[0] = 0
        times[k] = 0

        q = [(0, k)]  # (total_time, node)
        visit = set()

        while q:
            d, v = heapq.heappop(q)
            if v in visit:
                continue
            visit.add(v)

            for neighbor, weight in edges[v]:
                if neighbor not in visit and d + weight < times[neighbor]:
                    times[neighbor] = d + weight
                    heapq.heappush(q, (times[neighbor], neighbor))

        res = max(times)
        return -1 if res == float('inf') else res