class Solution:
    def findLexSmallestString(self, s: str, a: int, b: int) -> str:
        seen = set()
        queue = [s]
        ans = s
        n = len(s)

        while queue:
            curr = queue.pop(0)

            if curr in seen:
                continue

            seen.add(curr)
            ans = min(ans, curr)

            # Operation 1: Add a to odd indices
            chars = list(curr)
            for i in range(1, n, 2):
                chars[i] = str((int(chars[i]) + a) % 10)

            next1 = ''.join(chars)

            if next1 not in seen:
                queue.append(next1)

            # Operation 2: Rotate right by b positions
            next2 = curr[-b:] + curr[:-b]

            if next2 not in seen:
                queue.append(next2)

        return ans