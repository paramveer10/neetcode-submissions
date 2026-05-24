class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=0
        r=0
        seen=set()
        n=len(s)
        maxlen=0
        while(r<n):
            if s[r] in seen:
                seen.remove(s[l])
                l=l+1
            else:
                 seen.add(s[r])
                 maxlen=max(maxlen,r-l+1)
                 r=r+1
        return maxlen

        