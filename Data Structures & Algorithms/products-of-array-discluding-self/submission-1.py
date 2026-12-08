class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        zero_cnt = 0
        last_zero_idx = None
        product_sum = 1
        for idx, num in enumerate(nums):
            if num != 0:
                product_sum *= num
            else:
                last_zero_idx = idx
                zero_cnt += 1
        
        if last_zero_idx is not None:
            answer = [0] * len(nums)
            if zero_cnt == 1:
                answer[last_zero_idx] = product_sum
            return answer
        
        answer = []
        for num in nums:
            answer.append(int(product_sum / num))
        return answer