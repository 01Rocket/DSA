class Solution:
    def minMoves(self, nums: list[int], limit: int) -> int:
        diff = [0] * (2 * limit + 2)

        for i in range(len(nums) // 2):
            a = nums[i]
            b = nums[-1 - i]

            # Initially, assume 2 moves for every possible target sum
            diff[2] += 2
            diff[2 * limit + 1] -= 2

            # One move is enough in this range
            low = min(a, b) + 1
            high = max(a, b) + limit

            diff[low] -= 1
            diff[high + 1] += 1

            # Zero moves needed for the current pair sum
            s = a + b
            diff[s] -= 1
            diff[s + 1] += 1

        ans = float('inf')
        moves = 0

        for target in range(2, 2 * limit + 1):
            moves += diff[target]
            ans = min(ans, moves)

        return ans