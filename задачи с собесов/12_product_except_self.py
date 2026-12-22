class Solution:
    def productExceptSelf(self, nums):
        result = [1] * len(nums)
        prefix = suffix = 1
        for i, value in enumerate(nums):
            result[i] = prefix
            prefix *= value
        for i in range(len(nums) - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]
        return result
