class Solution:
    def singleNumber(self, nums):
        # Для каждого бита состояния (twos, ones) идут по циклу 00 → 01 → 10 → 00.
        ones = twos = 0
        for value in nums:
            ones = (ones ^ value) & ~twos
            twos = (twos ^ value) & ~ones
        return ones
