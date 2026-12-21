class Solution:
    def minimumDeletions(self, s: str) -> int:
        bCount = 0
        deletions = 0

        for ch in s:
            if ch == 'b':
                bCount += 1
            else:
                if bCount > 0:
                    deletions += 1
                    bCount -= 1

        return deletions