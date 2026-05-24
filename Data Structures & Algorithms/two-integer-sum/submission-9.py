class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen={}
        for i in range(0,len(nums)):
            seenelement=target-nums[i]
            if seenelement in seen:
                return [seen[seenelement],i]

            seen[nums[i]]=i
        
            
            

    