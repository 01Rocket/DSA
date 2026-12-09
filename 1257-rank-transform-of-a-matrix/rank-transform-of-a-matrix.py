class Solution:
    def matrixRankTransform(self, matrix: list[list[int]]) -> list[list[int]]:
        from collections import defaultdict

        m, n = len(matrix), len(matrix[0])

        # Group cells by their values
        groups = defaultdict(list)
        for i in range(m):
            for j in range(n):
                groups[matrix[i][j]].append((i, j))

        # Maximum rank in each row and column
        row_rank = [0] * m
        col_rank = [0] * n

        ans = [[0] * n for _ in range(m)]

        # Process values in increasing order
        for value in sorted(groups):
            cells = groups[value]

            # DSU for rows and columns
            parent = {}

            def find(x):
                if x not in parent:
                    parent[x] = x
                if parent[x] != x:
                    parent[x] = find(parent[x])
                return parent[x]

            def union(x, y):
                parent[find(x)] = find(y)

            # Connect rows and columns sharing this value
            for i, j in cells:
                union(i, j + m)

            # Find maximum previous rank in each component
            rank = defaultdict(int)

            for i, j in cells:
                root = find(i)
                rank[root] = max(
                    rank[root],
                    row_rank[i],
                    col_rank[j]
                )

            # Assign ranks
            for i, j in cells:
                r = rank[find(i)] + 1
                ans[i][j] = r

            # Update row and column ranks
            for i, j in cells:
                r = ans[i][j]
                row_rank[i] = max(row_rank[i], r)
                col_rank[j] = max(col_rank[j], r)

        return ans