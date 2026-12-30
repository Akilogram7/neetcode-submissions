class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        string_1 = {}
        string_2 = {}
        for i in s: 
            if (i in string_1): 
                string_1[i] += 1 
            else: 
                string_1[i] = 1
        for i in t: 
            if (i in string_2): 
                string_2[i] += 1 
            else: 
                string_2[i] = 1
        if (string_1 == string_2):
            return True
        return False
        