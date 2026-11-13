class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        n = len(arr)
        maxi = -1
        for i in range(len(arr)-1, -1, -1):
            current = arr[i]
            arr[i] = maxi
            maxi = max(current , maxi)
        return arr
