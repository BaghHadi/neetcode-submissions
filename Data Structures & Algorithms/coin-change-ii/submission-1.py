class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}
        def dfs(i, sm):
            res = 0
            if sm == amount :
                return 1
            if sm > amount :
                return 0
            if (i,sm) in memo :
                return memo[(i,sm)]
            for a in range(i,len(coins)):
                
                res = res + dfs(a,sm+coins[a])
                memo[(i,sm)] = res 
            return res
        return dfs(0,0)