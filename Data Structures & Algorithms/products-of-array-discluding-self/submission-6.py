class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n = len(nums)

        answer = [1] * n
        for i in range(1, n):
            # computes prefix sum
            answer[i] *= nums[i - 1] * answer[i - 1]

        suffix_ans = [1] * n
        for j in range(n - 2, -1, -1):
            # computes suffix sum
            suffix_ans[j] *= nums[j + 1] * suffix_ans[j + 1]
            answer[j] *= suffix_ans[j]

        return answer
        




