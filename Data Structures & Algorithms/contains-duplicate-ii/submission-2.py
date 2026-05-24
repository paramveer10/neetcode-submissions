class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        l=0
        r=0
        n=len(nums)
        window=set()
        while(r<n):
            if r-l+1>k+1:
                window.remove(nums[l])
                l=l+1
            if nums[r] in window:
                return True
            window.add(nums[r])

            
            r=r+1
        return False

            