class Solution:
    def minimumEffort(self, tasks: list[list[int]]) -> int:
        tasks.sort(key=lambda x: x[0] - x[1])

        ans = 0
        energy = 0

        for actual, minimum in tasks:
            required = max(0, minimum - energy)
            ans += required
            energy += required - actual

        return ans