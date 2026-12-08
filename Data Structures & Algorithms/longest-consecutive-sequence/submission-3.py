class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen_num = set(nums)
        longest_len = 0
        for num in nums:
            if (num - 1) in seen_num:
                continue

            length = 1
            while (num + 1) in seen_num:
                length += 1
                num += 1
            longest_len = max(longest_len, length)


        return longest_len

        