class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        remaining = 0
        slow_idx = 0
        for idx in range(len(nums)):
            if nums[idx] != val:
                print(nums)
                nums[slow_idx] = nums[idx]
                slow_idx += 1
                remaining += 1
        return remaining
        