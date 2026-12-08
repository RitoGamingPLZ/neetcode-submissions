class Solution:
    # def productExceptSelf(self, nums: List[int]) -> List[int]:
    #     zero_cnt = 0
    #     last_zero_idx = None
    #     product_sum = 1
    #     for idx, num in enumerate(nums):
    #         if num != 0:
    #             product_sum *= num
    #         else:
    #             last_zero_idx = idx
    #             zero_cnt += 1
        
    #     if last_zero_idx is not None:
    #         answer = [0] * len(nums)
    #         if zero_cnt == 1:
    #             answer[last_zero_idx] = product_sum
    #         return answer
        
    #     answer = []
    #     for num in nums:
    #         answer.append(int(product_sum / num))
    #     return answer

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        lprefix = [1] * len(nums)
        rprefix = [1] * len(nums)

        product_sum = 1
        for i in range(0, len(nums)):
            product_sum *= nums[i]
            lprefix[i] = product_sum

        product_sum = 1
        for i in range(len(nums) - 1, -1, -1):
            product_sum *= nums[i]
            rprefix[i] = product_sum

        answer = [0] * len(nums)
        answer[0] = rprefix[1]
        answer[-1] = lprefix[-2]
        for i in range(1, len(nums) - 1):
            answer[i] = lprefix[i - 1] * rprefix[i + 1]

        return answer
