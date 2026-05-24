class Solution:
    def reverseString(self, s: List[str]) -> None:
        low=0
        high=len(s)-1
        while(low<=high):
            temp=s[low]
            s[low]=s[high]
            s[high]=temp
            low=low+1
            high=high-1
        return s


        