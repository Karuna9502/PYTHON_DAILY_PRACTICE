class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = 0
        for i in range(0,n):
            total_sum = total_sum + nums[i]
        return((n*(n+1)//2) - total_sum)
