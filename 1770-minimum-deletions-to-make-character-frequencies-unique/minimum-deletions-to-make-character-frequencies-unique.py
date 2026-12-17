class Solution:
    def minDeletions(self, s: str) -> int:
        freq = [0] * 26

        for ch in s:
            freq[ord(ch) - ord('a')] += 1

        seen = set()
        deletions = 0

        for f in freq:
            while f > 0 and f in seen:
                f -= 1
                deletions += 1

            seen.add(f) if f > 0 else None

        return deletions