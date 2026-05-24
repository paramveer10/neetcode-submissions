class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        r = 0
        n = len(s)
        maxlen = 0
        freq = {}
        max_freq = 0   # track max frequency of a single char in the window

        while r < n:
            # add current character s[r] to freq
            freq[s[r]] = freq.get(s[r], 0) + 1
            max_freq = max(max_freq, freq[s[r]])

            # check if window is valid
            while (r - l + 1) - max_freq > k:
                freq[s[l]]= freq[s[l]]-1
                l += 1

            # update maxlen
            maxlen = max(maxlen, r - l + 1)

            # expand window
            r += 1

        return maxlen
            


        