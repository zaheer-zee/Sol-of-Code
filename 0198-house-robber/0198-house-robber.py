class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        def rec(i,nums,dp):
            if i >= len(nums):
                return 0

            if dp[i] != -1:
                return dp[i]
            take = nums[i] + rec(i+2,nums,dp)
            not_take = rec(i+1, nums,dp)
            dp[i] = max(take,not_take)
            return dp[i]

        dp = [-1]*n

        return rec(0,nums,dp)
        # summ = []
        # n = len(nums)
        # for i in range(0,n,2):
        #     store = 0
        #     def tip(n,i,nums):
        #         nonlocal store
        #         if i == n:
        #             return 
                    
        #         store += nums[i]
        #         return tip(n,i+1,nums)
        #     tip(n,i,nums)
        #     summ.append(store)
        # return summ



                


        