class Solution:
    def numWays(self, words: list[str], target: str) -> int:
        MOD = 10**9 + 7

        n = len(words)
        m = len(words[0])
        k = len(target)

        # Count character frequencies at each column
        freq = [[0] * 26 for _ in range(m)]

        for word in words:
            for j, ch in enumerate(word):
                freq[j][ord(ch) - ord('a')] += 1

        # dp[i] = number of ways to form first i characters of target
        dp = [0] * (k + 1)
        dp[0] = 1

        for j in range(m):
            for i in range(k - 1, -1, -1):
                count = freq[j][ord(target[i]) - ord('a')]

                dp[i + 1] = (dp[i + 1] + dp[i] * count) % MOD

        return dp[k]