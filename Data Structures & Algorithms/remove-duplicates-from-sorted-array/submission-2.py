class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        off = 0
        res = 1
        cm = 1

        while (cm < len(nums)):
            if(nums[cm] == nums[cm-1]):
                cm += 1
                continue

            nums[off+1] = nums[cm]
            off += 1
            res += 1
            cm += 1
        
        return res
        