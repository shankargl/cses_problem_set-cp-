'''
lc:2492
You are given a positive integer n representing n cities numbered from 1 to n. 
You are also given a 2D array roads where roads[i] = [ai, bi, distancei] indicates that there is a 
bidirectional road between cities ai and bi with a distance equal to distancei. The cities graph is not necessarily connected.

The score of a path between two cities is defined as the minimum distance of a road in this path.

Return the minimum possible score of a path between cities 1 and n.

Note:

A path is a sequence of roads between two cities.
It is allowed for a path to contain the same road multiple times, and you can 
visit cities 1 and n multiple times along the path.
The test cases are generated such that there is at least one path between 1 and n.

approch : just find minimum edge(dist) because we can go and reverse back to our destiny

'''
from collections import defaultdict,deque

class Solution:
    def minScore(self, n: int, roads: list[list[int]]) -> int:
        adj=defaultdict(list)
        res=float('inf')
        for i,j,k in roads:
            adj[i].append((j,k))
            adj[j].append((i,k))

        q=deque()
        q.append(1)
        vis=set()
        vis.add(1)
        while q:
            path=q.popleft()

            for nei,dist in adj[path]:
                res=min(res,dist)
                if nei not in vis:
                    vis.add(path)
                    q.append(nei)

        return res