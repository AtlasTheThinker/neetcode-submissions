class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        last_added = nums[0]
        slow_idx = 0
        unique = 0
        for idx in range(len(nums)):
            if nums[idx] > nums[slow_idx]:
                slow_idx += 1
                nums[slow_idx] = nums[idx]
                unique += 1
        return unique + 1

        