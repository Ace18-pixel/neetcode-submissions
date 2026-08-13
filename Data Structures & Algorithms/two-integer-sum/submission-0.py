class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for x in range (len(nums)):
            new = target - nums[x]
            if new in seen:
                return[seen[new],x]
            seen[nums[x]]=x