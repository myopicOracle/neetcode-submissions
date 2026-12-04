class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # save all counts in dict
        # convert dict to array 

        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
            # print("count:", count)

        index = []
        for num, cnt in count.items():
            # print("num:", num, " | ", "cnt:", cnt)
            index.append([num, cnt])
            # print("index:", index)

        # print("index:", index)
        index.sort(key=lambda i : i[1], reverse=True)
        # print("index:", index)

        return [ ele[0] for ele in index[:k]]
        

        