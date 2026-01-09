class Solution:
    def canBeIncreasing(self, nums: List[int]) -> bool:
        def isStrictlyIncreasing(arr):
            for i in range(1, len(arr)):
                if arr[i] <= arr[i-1]:
                    return False
            return True
        
        # Check if already strictly increasing
        if isStrictlyIncreasing(nums):
            return True
        
        # Try removing each element
        for i in range(len(nums)):
            new_arr = nums[:i] + nums[i+1:]
            if isStrictlyIncreasing(new_arr):
                return True
        
        return False