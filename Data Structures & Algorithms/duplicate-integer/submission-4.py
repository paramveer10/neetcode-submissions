class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        lset=set(nums)
        setlen=len(lset)
        listlen=len(nums)
        if setlen==listlen:
            return False
        else:
            return True 
        