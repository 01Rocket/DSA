class Solution:
    def waysToMakeFair(self, nums: list[int]) -> int:
        even = sum(nums[::2])
        odd = sum(nums[1::2])

        left_even = 0
        left_odd = 0
        count = 0

        for i, num in enumerate(nums):
            if i % 2 == 0:
                even -= num
            else:
                odd -= num

            if left_even + odd == left_odd + even:
                count += 1

            if i % 2 == 0:
                left_even += num
            else:
                left_odd += num

        return count