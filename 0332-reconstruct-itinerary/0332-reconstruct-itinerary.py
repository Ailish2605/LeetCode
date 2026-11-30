class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        adjl = defaultdict(list)
        for ticket in tickets:
            heapq.heappush( adjl[ticket[0]] , ticket[1] )   
        path = []
        def dfs( node = "JFK" ):
            while adjl[node]:
                next_node = heapq.heappop( adjl[node] )
                dfs( next_node )
            path.append( node )
            return path if len(tickets) + 1 == len(path) else None
        return dfs()[::-1]