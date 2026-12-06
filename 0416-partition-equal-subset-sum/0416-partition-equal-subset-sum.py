class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        n = len(nums)
        
        total = sum(nums)

        dp = [[-1]*(total + 1) for _ in range(n)]

        if n == 1:
            return False 

        if total % 2 == 1:
            return False

        def rec(i,nums,summ,total):
            
            if i == n:
                return False 

            elif summ == (total//2):
                return True 

            elif summ > (total//2):
                return False

            elif dp[i][summ] != -1:
                return dp[i][summ]

            take = rec(i+1,nums,nums[i] + summ, total)

            not_take = rec(i+1,nums,summ,total)

            dp[i][summ] = take or not_take

            return dp[i][summ]

        return rec(0,nums,0,total)


        