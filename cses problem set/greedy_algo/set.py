'''
You are given a 2D integer array intervals where intervals[i] = [starti, endi] 
represents all the integers from starti to endi inclusively.

A containing set is an array nums where each interval from intervals has at least two 
integers in nums.

For example, if intervals = [[1,3], [3,7], [8,9]], then [1,2,4,7,8,9] and [2,3,4,8,9] are 
containing sets.
Return the minimum possible size of a containing set.

 

Example 1:

Input: intervals = [[1,3],[3,7],[8,9]]
Output: 5
Explanation: let nums = [2, 3, 4, 8, 9].
It can be shown that there cannot be any containing array of size 4.

'''

class Solution:
    def intersectionSizeTwo(self, intervals: list[list[int]]) -> int:
        N=len(intervals)
        intervals.sort(key=lambda x : (x[1],-x[0]))

        ans=0
        p1,p2=-1,-1

        for left,right in intervals:
            if p2<left:
                ans+=2
                p1=right-1
                p2=right

            elif p1<left:
                ans+=1
                p1,p2=p2,right

        return ans