class Solution:
    def climbStairs(self, n: int) -> int:
        dp = {}

        def tip(n):
            if n <= 2:
                return n

            if n in dp:
                return dp[n]

            dp[n] = tip(n-1) + tip(n-2)

            return dp[n]

        return tip(n)


