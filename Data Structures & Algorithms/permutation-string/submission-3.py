class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        n = len(s1)
        freq1 = [0] * 26
        for ch in s1:
            freq1[ord(ch) - ord('a')] += 1

        freq2 = [0] * 26
        for i in range(n):
            ch = s2[i]
            freq2[ord(ch) - ord('a')] += 1
        
        if freq1 == freq2:
            return True
        
        l = 0
        r = n

        while r < len(s2):
            ch = s2[l]
            freq2[ord(ch) - ord('a')] -= 1
            freq2[ord(s2[r]) - ord('a')] += 1
            if freq1 == freq2:
                return True
            l += 1
            r += 1
        
        return False



        




            
        return False

        