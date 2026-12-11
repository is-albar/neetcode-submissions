class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i = 0
        j = len(nums) - 1

        while i<j:
            total = nums[i] + nums[j]

            if total == target:
                return[i, j]

            elif total < target:
                i += 1

            else:
                j -= 1

        return []