class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        s=word1+word2
        l1=len(word1)
        l2=len(word2)
        low1=0
        low2=len(word1)
        s=list(s)
        merge=[]
        n=len(s)
        while(low1<l1 and low2<n):
            merge.append(s[low1])
            merge.append(s[low2])
            low1=low1+1
            low2=low2+1
        while low1 < l1:
            merge.append(s[low1])
            low1 = low1 + 1

        # Append leftovers from word2 (if any)
        while low2 < n:
            merge.append(s[low2])
            low2 = low2 + 1

        return "".join(merge)


        