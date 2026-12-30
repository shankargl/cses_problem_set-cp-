'''

Given an undirected weighted graph where certain nodes contain recharge stations, 
find the minimum initial fuel required to travel from node 1 to node N.

Each edge consumes a certain amount of fuel, and visiting a recharge station refills the 
fuel tank to its initial capacity.

The goal was to determine the minimum tank capacity required to reach the destination.

This could be approached using binary search on the answer combined with BFS to 
check whether the destination was reachable with a given capacity.

'''

from collections import deque

def can_reach(n, adj, station, capacity):

    q = deque([(1, capacity)])

    best = [-1] * (n + 1)
    best[1] = capacity

    while q:
        node, fuel = q.popleft()

        if node == n:
            return True

        if fuel < best[node]:
            continue

        for nei, wt in adj[node]:

            if fuel >= wt:

                new_fuel = fuel - wt

                if station[nei]:
                    new_fuel = capacity

                if new_fuel > best[nei]:
                    best[nei] = new_fuel
                    q.append((nei, new_fuel))

    return False



def minimum_capacity(n, adj, station):

    low = 0
    high = 10**18
    ans = -1

    while low <= high:

        mid = (low + high) // 2

        if can_reach(n, adj, station, mid):
            ans = mid
            high = mid - 1

        else:
            low = mid + 1
 
    return ans
    
print(minimum_capacity(5, {1: [(2, 10), (3, 20)], 2: [(4, 15), (5, 25)], 3: [(4, 30)], 4: [(5, 20)], 5: []}, [ True,False,False,False,True,True]))