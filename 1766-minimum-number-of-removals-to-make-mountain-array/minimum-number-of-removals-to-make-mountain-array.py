class Solution:
    def minimumMountainRemovals(self, nums: list[int]) -> int:
        n = len(nums)

        # LIS ending at each index
        lis = [1] * n

        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    lis[i] = max(lis[i], lis[j] + 1)

        # LDS starting at each index
        lds = [1] * n

        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n):
                if nums[j] < nums[i]:
                    lds[i] = max(lds[i], lds[j] + 1)

        # Find the longest valid mountain
        longest = 0

        for i in range(1, n - 1):
            if lis[i] > 1 and lds[i] > 1:
                longest = max(longest, lis[i] + lds[i] - 1)

        return n - longest