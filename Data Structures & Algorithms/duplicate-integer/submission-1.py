class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numssize=len(nums)
        seen=set(nums)
        setsize=len(seen)
        if numssize==setsize:
            return False
        else:
            return True
        