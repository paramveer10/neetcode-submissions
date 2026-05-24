class Solution:
    def validPalindrome(self, s: str) -> bool:
        low=0
        high=len(s)-1
        while(low<high):
            if s[low]!=s[high]:
                sllist=list(s)
                sllist.pop(low)
                sllist="".join(sllist)
                srlist=list(s)
                srlist.pop(high)
                srlist="".join(srlist)
                return(sllist==sllist[::-1] or srlist==srlist[::-1])
                
            low=low+1
            high=high-1
        return True
        