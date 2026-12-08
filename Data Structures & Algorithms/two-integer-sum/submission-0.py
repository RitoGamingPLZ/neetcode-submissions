class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_diff = dict()
        for idx, num in enumerate(nums):
            seen_diff[target - num] = idx

        for idx, num in enumerate(nums):
            if num in seen_diff and idx != seen_diff[num]:
                return sorted([idx, seen_diff[num]])