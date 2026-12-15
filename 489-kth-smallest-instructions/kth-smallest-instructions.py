class Solution:
    def kthSmallestPath(self, destination: list[int], k: int) -> str:
        v, h = destination
        ans = []

        while h > 0 and v > 0:
            # Number of paths starting with H
            count = comb(h + v - 1, v)

            if k <= count:
                ans.append('H')
                h -= 1
            else:
                ans.append('V')
                k -= count
                v -= 1

        ans.extend(['H'] * h)
        ans.extend(['V'] * v)

        return ''.join(ans)