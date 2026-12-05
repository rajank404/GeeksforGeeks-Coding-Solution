class Solution:
    def upperBound(self, arr, target):
        # code here
        ans = len(arr)
        l = 0
        h = len(arr) - 1
        while l <= h:
            mid = l + (h - l) // 2
            if arr[mid] > target:
                ans = mid
                h = mid - 1
            else:
                l = mid + 1
        return ans