'''
lc problem: 2405
Given a string s, partition the string into one or more substrings such that the characters 
in each substring are unique. That is, no letter appears in a single substring more than once.

Return the minimum number of substrings in such a partition.

Note that each character should belong to exactly one substring in a partition.


'''
class Solution:
    def partitionString(self, s: str) -> int:
        N=len(s)
        ans=0
        seen=set()     #O(n)-space
        for i in range(N):   #O(n)-time
            if s[i] not in seen:
                seen.add(s[i])
            else:
                ans+=1
                seen.clear()
                seen.add(s[i])
            #print(seen,ans)
        if len(seen)>0:
            ans+=1
        return ans