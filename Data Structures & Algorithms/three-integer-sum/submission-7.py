class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Sort the array.
        # Fix one number and use two pointers to find the other two.
        # If sum is too small, move left forward; if too large, move right backward.
        # Skip duplicate values to avoid duplicate triplets.        

        nums.sort()
        res = []

        for i in range(len(nums)):

            # skip dupe of fixed ele
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            l, r = i + 1, len(nums) - 1

            while l < r:
                target = nums[i] + nums[l] + nums[r]

                if target > 0:
                    r -= 1

                elif target < 0:
                    l += 1

                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1

                    # skip dupes of pointer ele
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

        return res
