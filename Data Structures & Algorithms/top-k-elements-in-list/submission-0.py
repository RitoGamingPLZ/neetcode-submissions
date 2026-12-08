class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnt = defaultdict(int)
        for num in nums:
            cnt[num] += 1
        
        sorted_num = sorted([(freq, num) for num, freq in cnt.items()], reverse=True)
        return [num for (freq, num) in sorted_num[:k]]

        