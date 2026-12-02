class Solution:
    def trimMean(self, arr: list[int]) -> float:
        arr.sort()

        k = len(arr) // 20

        arr = arr[k:len(arr) - k]

        return sum(arr) / len(arr)