class Solution:
    def createSortedArray(self, instructions: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(instructions)
        M = 100000

        bit = [0] * (M + 1)

        def update(i):
            while i <= M:
                bit[i] += 1
                i += i & -i

        def query(i):
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s

        ans = 0

        for i, x in enumerate(instructions):
            less = query(x - 1)
            greater = i - query(x)

            ans = (ans + min(less, greater)) % MOD

            update(x)

        return ans