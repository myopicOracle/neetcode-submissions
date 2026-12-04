class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # this is a two-pass update in place 

        res = [1] * len(nums)
        # print(res)

        # left->right
        prefix = 1
        for i in range(len(nums)):
            res[i] *= prefix
            prefix *= nums[i]

        # right->left
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]

        return res