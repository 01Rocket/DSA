class Solution:
    def getSmallestString(self, n: int, k: int) -> str:
        ans = ['a'] * n
        k -= n

        for i in range(n - 1, -1, -1):
            val = min(25, k)
            ans[i] = chr(ord('a') + val)
            k -= val

        return ''.join(ans)