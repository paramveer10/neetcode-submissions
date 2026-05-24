class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numslen=len(nums)
        numsset=set(nums)
        lennumsset=len(numsset)
        if numslen==lennumsset:
            return False
        else:
            return True
        