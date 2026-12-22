class Solution:
    def trap(self, height):
        left, right = 0, len(height) - 1
        low = high = water = 0
        while left < right:
            if height[left] <= height[right]:
                low = max(low, height[left])
                water += low - height[left]
                left += 1
            else:
                high = max(high, height[right])
                water += high - height[right]
                right -= 1
        return water
