class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = set()
        d = {}
        for i in range(len(nums)):
            k = target-nums[i]
            if k in seen:
                return [d[k],i]
            seen.add(nums[i])
            d[nums[i]] = i
        
        
        