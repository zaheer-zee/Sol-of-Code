class Solution:
    def rob(self, nums: list[int]) -> int:
        def rec(i,end,dp):

            if i > end:
                return 0

            if dp[i] != -1:
                return dp[i]
            
            take = nums[i] + rec(i+2,end,dp)
            not_take = rec(i+1, end ,dp)
            
            dp[i] = max(take,not_take)
            return dp[i]

        dp = [-1] * len(nums)

        if len(nums) == 1:
            return nums[0]
        case1 = rec(0,len(nums) - 2,[-1] * len(nums)) 
        case2 = rec(1,len(nums) - 1,[-1] * len(nums))

        return max(case1,case2)       