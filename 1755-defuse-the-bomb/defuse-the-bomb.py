class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        n = len(code)
        res = [0] * n

        if k == 0:
            return res

        total = 0

        if k > 0:
            for i in range(1, k + 1):
                total += code[i % n]

            for i in range(n):
                res[i] = total
                total -= code[(i + 1) % n]
                total += code[(i + k + 1) % n]

        else:
            k = -k

            for i in range(1, k + 1):
                total += code[(n - i) % n]

            for i in range(n):
                res[i] = total
                total -= code[(i - k) % n]
                total += code[i]

        return res