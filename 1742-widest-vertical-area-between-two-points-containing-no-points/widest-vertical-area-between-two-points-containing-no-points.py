class Solution:
    def maxWidthOfVerticalArea(self, points: list[list[int]]) -> int:
        # Extract x coordinates
        x_coordinates = [point[0] for point in points]

        # Sort x coordinates
        x_coordinates.sort()

        # Find maximum difference
        max_width = 0

        for i in range(1, len(x_coordinates)):
            difference = x_coordinates[i] - x_coordinates[i - 1]

            max_width = max(max_width, difference)

        return max_width