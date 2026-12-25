class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k = len(nums)-k

        def QuikSort(l,r):
            p, pivot = l, nums[r]
            for i in range(l,r):
                if nums[i] <= pivot :
                    nums[p], nums[i] = nums[i], nums[p]
                    p +=1
            nums[p], nums[r] = nums[r], nums[p]

            if p > k :
                return QuikSort(l,p-1)
            elif p < k :
                return QuikSort(p+1,r)
            else : 
                return nums[p]
        return QuikSort(0,len(nums)-1)