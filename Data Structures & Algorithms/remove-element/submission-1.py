class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        slow_idx = 0
        for idx in range(len(nums)):
            if nums[idx] != val:
                nums[slow_idx] = nums[idx]
                slow_idx += 1
        return slow_idx
        