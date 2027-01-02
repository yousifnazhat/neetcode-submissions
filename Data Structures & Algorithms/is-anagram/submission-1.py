class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freq_s = {}
        freq_t = {}

        #building teh freq diction for s
        for char in s:
            freq_s[s] + 1
        
        for char in t:
            freq_t[t] + 1

        if freq_s == freq_t:
            return True
        else:
            return False