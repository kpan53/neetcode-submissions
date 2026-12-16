class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        # countS, countT = {}, {}
        countArray = [0] * 26 # We can use the constraint of t and s only consisting of lowercase letters
        for i in range(len(s)): # We know the length will be the same
            countArray[ord(s[i]) - ord("a")] += 1 # We'll add when we see a letter in s, and subtract when we see a letter in t
            countArray[ord(t[i]) - ord("a")] -= 1 # if t and s are palindromes, then the countArray would be filled with 0's
        
        for values in countArray:
            if values != 0:
                return False
            
        return True




        
        