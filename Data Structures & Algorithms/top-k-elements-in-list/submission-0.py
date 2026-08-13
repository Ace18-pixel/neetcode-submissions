class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = sorted(
            Counter(nums).items(), key= lambda x:x[1], reverse = True)
        ans =[]
        for y in range (k):
            ans.append(count[y][0])
        return ans
            