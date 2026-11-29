class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # This is a two-pointer / sliding-window approach.
        # The window is represented by [left, right], with length (r - l + 1).
        # Window validity (no duplicate characters) is tracked using a hashset.
        # The right pointer expands the window by introducing new characters.
        # When right encounters a duplicate, advance left and remove characters
        # from the hashset until the duplicate is eliminated.
        # Once the window is valid, update the longest substring length.

        seen = set()
        l, longest = 0, 0
        
        for r in range(len(s)):

            # shrink window until valid
            while s[r] in seen:
                seen.remove(s[l])
                l += 1

            # expand window when valid
            seen.add(s[r])

            # find max of current and prev longest window
            window = r - l + 1
            longest = max(longest, window)

        return longest




        # # this is sliding window approach
        # # the window is represented by a hashset
        # # window is expanded next non-repeating found
        # # window is shrunk by removing earliest repeat from hashset

        # seen = set()
        # longest, streak = 0, 0

        # for i in range(len(s)):
        #     curr = s[i]

        #     if curr not in seen:
        #         streak += 1

        #     else:
        #         seen.remove(curr)
        #         streak = 0

        #     seen.add(curr)
        #     longest = max(longest, streak)

        # return longest        