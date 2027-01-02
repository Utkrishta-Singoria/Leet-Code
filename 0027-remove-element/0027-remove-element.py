class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        valcount = 0
        for i in range(len(nums)):
            if nums[i] == val:
                valcount += 1
        for i in range(valcount):
            nums.remove(val)
            # nums.append("_")
        return len(nums)              