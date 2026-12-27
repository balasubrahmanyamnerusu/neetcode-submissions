class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        suffix = [1]
        product = 1
        k = len(nums)
        for i in range(1, k):
            product *= nums[i-1]
            prefix.append(product)
        product = 1
        for i in range(k-2, -1, -1):
            product *= nums[i+1]
            suffix.append(product)
        product = []
        for i in range(k):
            product.append(prefix[i]*suffix[k-i-1])
        return product