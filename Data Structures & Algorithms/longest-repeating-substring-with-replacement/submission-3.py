class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # window
        # pointer?
        # invalidate when > number of replacements
        # store counts of each char in hashmap
        # decrease count when invalid
        # choose max of all count.values() as comparator 

        count = {}
        longest, l, r = 0, 0, 0

        while r < len(s):
            # window = r - l + 1

            # store counts of each char in hashmap
            count[s[r]] = count.get(s[r], 0) + 1

            # invalidate when > number of replacements
            if (r - l + 1) - max(count.values()) > k:
                # decrease count when invalid
                count[s[l]] -= 1
                # shrink window
                l += 1

            longest = max(longest, r - l + 1)
            r += 1
            
        return longest



        # for char in s:
        # # store counts of each char in hashmap
        #     count[char] = count.get(count[char], 0) + 1

        # # choose max of all count.values() as comparator
        #     max(count.values())

        # # invalidate when > number of replacements
        #     if ... > k
            
        # # decrease count when invalid
        #     count[char] -= 1