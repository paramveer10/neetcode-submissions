class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        setnums=set(nums)
        s=len(setnums)
        l=len(nums)
        if s==l:
            return False
        else:
            return True
        