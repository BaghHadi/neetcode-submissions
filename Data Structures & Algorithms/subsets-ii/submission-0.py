class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        subset = []
        check = set()
        def dfs(i):
            if i>= len(nums):
                if tuple(subset) not in check : 
                    res.append(subset.copy())
                    check.add(tuple(subset))
                return
            
            subset.append(nums[i])
            dfs(i+1)
            subset.pop()
            dfs(i+1)
        dfs(0)
        return res
        