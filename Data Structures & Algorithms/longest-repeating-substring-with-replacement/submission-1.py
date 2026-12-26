class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        l = 0
        r = 0

        n = len(s)

        map = {}
        maxlen = 0
        maxfreq = 0
        while r < n:
            map[s[r]] = map.get(s[r], 0) + 1
            maxfreq = max(maxfreq, map[s[r]])
            while r - l + 1 - maxfreq > k:
                map[s[l]] -= 1
                if map[s[l]] == 0:
                    del map[s[l]]
                l += 1
            maxlen = max(maxlen, r - l + 1)
            r += 1
        return maxlen


        