class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i in range(0,len(nums)):
            ch=target-nums[i]
            if ch in seen:
                return [seen[ch],i]
            seen[nums[i]]=i
    