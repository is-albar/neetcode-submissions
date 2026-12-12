class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        arr = []
        for i in range(len(nums)):
            arr.append((nums[i], i))

        arr.sort()