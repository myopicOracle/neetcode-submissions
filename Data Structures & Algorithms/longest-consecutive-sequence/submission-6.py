class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # no need to sort
        # need to remove dupes
        deduped = set(nums)

        # streak init 1 b/c capture seq head
        longest, streak = 0, 1
        for num in deduped:

            # check if this num is head of seq
            if (num - 1) not in deduped:
                curr_num = num
                
                # count max of this seq
                while (curr_num + 1) in deduped:
                    streak += 1
                    curr_num += 1

                # this seq finished, so:
                # store max of this seq and all seqs
                longest = max(longest, streak)
                # reset streak after each seq
                streak = 1

        return longest