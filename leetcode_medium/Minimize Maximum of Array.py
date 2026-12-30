'''
problem no: 2439
You are given a 0-indexed array nums comprising of n non-negative integers.

In one operation, you must:

Choose an integer i such that 1 <= i < n and nums[i] > 0.
Decrease nums[i] by 1.
Increase nums[i - 1] by 1.
Return the minimum possible value of the maximum integer of nums after 
performing any number of operations.

approch : first value is always the minimum maximum value we can get , so anwer of my always greater than 
          that ,so when we have elements. its only possible to get minimum maximum when we divide 
          there sum by length.
'''
class Solution:
    def minimizeArrayValue(self, nums: list[int]) -> int:
        N=len(nums)
        ans=nums[0]
        total=nums[0]
        for i in range(1,N):
            total+=nums[i]
            new=ceil(total/(i+1))
            ans=max(ans,new)

        return ans