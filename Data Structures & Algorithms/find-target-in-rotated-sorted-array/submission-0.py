class Solution:
    def search(self, nums: List[int], target: int) -> int:
        result = -1
        def findMinInd(nums):
            l, r = 0, len(nums)-1
            while l<r:
                m= (l+r)//2
                if nums[m] > nums[r]:
                    l = m+1
                elif nums[m] <= nums[r]:
                    r = m
            return r
        def binarySearch(nums, target):
            result = -1
            l, r = 0, len(nums)-1
            while l<r:
                m = (l+r)//2
                if nums[m] == target:
                    result = m
                    break
                elif nums[m] < target:
                    l = m+1
                else:
                    r = m
            if len(nums) and nums[r] == target: result = r
            return result
        minInd = findMinInd(nums)
        # print(minInd)
        result = binarySearch(nums[:minInd], target)
        if result == -1:
            result = binarySearch(nums[minInd:], target)
            if result != -1:
                result = minInd + result
        return result