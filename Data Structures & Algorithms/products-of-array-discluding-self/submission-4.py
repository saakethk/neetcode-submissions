class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        num_zeros = 0
        non_zero_product = 1
        for num in nums:
            if num != 0:
                non_zero_product *= num
            else:
                num_zeros += 1

        n = len(nums)
        if num_zeros > 1:
            # case for greater than one zero
            return [0] * n

        answer = [non_zero_product] * n
        for i in range(n):
            
            if num_zeros == 1 and nums[i] != 0:
                # one zero case
                answer[i] = 0
            elif nums[i] != 0:
                # no zeros case
                answer[i] //= nums[i]

        return answer




