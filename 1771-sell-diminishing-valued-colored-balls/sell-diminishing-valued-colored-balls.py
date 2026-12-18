class Solution:
    def maxProfit(self, inventory: list[int], orders: int) -> int:
        MOD = 10**9 + 7
        inventory.sort(reverse=True)
        inventory.append(0)
        ans = 0

        for i in range(len(inventory) - 1):
            a, b = inventory[i], inventory[i + 1]
            count = i + 1
            total = (a - b) * count

            if orders >= total:
                ans += count * (a + b + 1) * (a - b) // 2
                orders -= total
            else:
                q, r = divmod(orders, count)
                ans += count * q * (2 * a - q + 1) // 2
                ans += r * (a - q)
                break

        return ans % MOD