class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        map = {}
        l = 0
        r = 0
        maxlen = 0
        while r < len(s):
            ch = s[r]
            map[ch] = map.get(ch, 0) + 1
            if ch in map:
                while map[ch] > 1:
                    map[s[l]] -= 1
                    if map[s[l]] == 0:
                        del map[s[l]]
                    l += 1
            maxlen = max(maxlen, r - l + 1)
            r += 1
        
        return maxlen


            
        