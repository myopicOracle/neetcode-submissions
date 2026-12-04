class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # sliding window with pointers 
        # core logic is to check when window becomes invalid, then make valid 
        # make valid is shrinking until dupe no longer encountered

        uniques = set()

        l, longest = 0, 0

        for r in range(len(s)):

            while s[r] in uniques:
                uniques.remove(s[l])
                l += 1

            uniques.add(s[r])
            longest = max(longest, r - l + 1)

        return longest
