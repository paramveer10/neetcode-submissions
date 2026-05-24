class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        seens={}
        seent={}
        for i in range(0,len(s)):
            seens[s[i]]=seens.get(s[i],0)+1
            seent[t[i]]=seent.get(t[i],0)+1
        for i in seens:
            if seens[i]!=seent.get(i,0):
                return False
        return True
        