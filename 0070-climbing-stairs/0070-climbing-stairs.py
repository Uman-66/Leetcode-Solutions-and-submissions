class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
            
        # prev2 is ways(n-2), prev1 is ways(n-1)
        prev2 = 1 # ways to reach step 1
        prev1 = 2 # ways to reach step 2
        
        for i in range(3, n + 1):
            current = prev1 + prev2
            # Shift the variables for the next iteration
            prev2 = prev1
            prev1 = current
            
        return prev1