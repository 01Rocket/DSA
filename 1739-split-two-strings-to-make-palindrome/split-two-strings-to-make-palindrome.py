class Solution:
    def checkPalindromeFormation(self, a: str, b: str) -> bool:
        
        def check(x, y):
            left, right = 0, len(x) - 1

            while left < right and x[left] == y[right]:
                left += 1
                right -= 1

            remaining = x[left:right + 1]

            return remaining == remaining[::-1] or y[left:right + 1] == y[left:right + 1][::-1]

        return check(a, b) or check(b, a)