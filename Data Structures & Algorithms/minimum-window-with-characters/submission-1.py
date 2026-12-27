class Solution:
    def minWindow(self, s: str, t: str) -> str:
        n = len(s)
        m = len(t)
        freq = [0] * 128
        for ch in t:
            freq[ord(ch)] += 1
        
        l = 0
        r = 0

        minlen = n + 1
        sIdx = -1
        cnt = 0
        while r < n:
            ch = ord(s[r])
            if freq[ch] > 0:
                cnt += 1
            
            freq[ch] -= 1

            while cnt == m:
                if r - l + 1 < minlen:
                    minlen = r - l + 1
                    sIdx = l
                ch = ord(s[l])
                freq[ch] += 1
                if freq[ch] > 0:
                    cnt -= 1
                l += 1
            r += 1
            
        return "" if minlen == n + 1 else s[sIdx:sIdx + minlen]

            




