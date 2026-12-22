class Solution:
    def search(self, nums, target):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[left] <= nums[mid]:
                go_left = nums[left] <= target < nums[mid]
            else:
                go_left = not (nums[mid] < target <= nums[right])
            if go_left:
                right = mid - 1
            else:
                left = mid + 1
        return -1
