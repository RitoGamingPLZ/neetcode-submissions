class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen_num = set()
        for num in nums:
            if num in seen_num:
                return True
            seen_num.add(num)

        return False