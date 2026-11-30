class Solution:

    def encode(self, strs: List[str]) -> str:
        # use f"{len(s)}#{s}" to encode

        print("encode -> strs:", strs)

        return "".join([f"{len(s)}#{s}" for s in strs])


    def decode(self, s: str) -> List[str]:
        # use pointer(s) - 3 pointers
        # remember there are two relevant sub-subtrings for each substring, length and string 

        # print("decode -> s:", s)

        res = []
        length, i, start, end = 0, 0, 0, 0

        while i < len(s):
            curr = s[i]

            if curr == "#":
                length = int(s[ end : i])
                start = i + 1
                end = start + length

                substr = s[ start : end ]
                # print("substr:", substr)
                res.append(substr)
                # print("res:", res)

                i = end
          
            i += 1

        return res



        # length, start, end = 0, 0, 0

        # while i < len(s):
        #     curr = s[i]

        #     if curr == "#":
        #         end = i - 1


        #         start = i + 1

        #     substr = s[start]

        # # length = end of this substr to '#' of next
        # s[last_end:]