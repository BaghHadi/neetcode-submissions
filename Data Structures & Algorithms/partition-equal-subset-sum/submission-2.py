class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        memo = {}
        def dfs(i,sum1,sum2):
            if (i, sum1, sum2) in memo :
                return memo[(i,sum1,sum2)]
            if i == len(nums) and sum1==sum2 :
                return True
            if i < len(nums):
                if dfs(i+1,sum1+nums[i],sum2):
                    return True
                if dfs(i+1,sum1,sum2+nums[i]):
                    return True
            memo[(i,sum1,sum2)] = False
            return False
        return dfs(0,0,0)