class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Greedy, working backwards from the destination.
        # Track the leftmost position that can reach the destination.
        # Move the goal backwards whenever an earlier position can reach it.
        # If the goal reaches index 0, return True.

        reachable = len(nums) - 1

        for i in range(len(nums) - 1, -1, -1):

            # if goal can be reached from current index, decrease goal
            if i + nums[i] >= reachable:
                reachable = i

            # goal has to be 0 at end of loop for condition to be true
            if reachable == 0:
                return True

        return False