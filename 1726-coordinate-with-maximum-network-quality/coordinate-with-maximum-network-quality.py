class Solution:
    def bestCoordinate(self, towers: list[list[int]], radius: int) -> list[int]:
        max_quality = -1
        result = [0, 0]

        for x in range(51):
            for y in range(51):
                total = 0

                for tx, ty, q in towers:
                    d = math.sqrt((tx - x) ** 2 + (ty - y) ** 2)

                    if d <= radius:
                        total += math.floor(q / (1 + d))

                if total > max_quality:
                    max_quality = total
                    result = [x, y]

        return result