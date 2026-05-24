class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        s = re.sub(r'[^a-z0-9]', '', s)
        low=0
        high=len(s)-1
        while(low<high):
            if s[low]!=s[high]:
                return False
            low=low+1
            high=high-1
        return True
            
        