class Solution:
    def climbStairs(self, n: int) -> int:
        # 0: 0
        # 1: 1
        # 2: 2
        # 3: 3 (1 1 1) (1 2) (2 1)
        # 4: 5 (1 1 1 1) (2 2) (1 1 2) (1 2 1) (2 1 1)
        # 5: 
        if n == 0:
            return 0
        if n == 1:
            return 1
        if n == 2:
            return 2
            
        return self.climbStairs(n - 1) + self.climbStairs(n - 2)