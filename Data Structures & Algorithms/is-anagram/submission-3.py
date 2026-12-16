class Solution:
    def isAnagram(self, s: str, t: str) -> bool:       
        '''
            One approach would be to count each letter present in each string in a HashMap
            The key would be the characters and the value would be the amount of times its in the string
            We can then check if both HashMaps match up ---> If so, then its an anagram, if not then its not

            Time Complexity: O(s + t)
            Space Complexity: O(s + t)
        '''
                
        if len(s) != len(t): # We know if they aren't the same length, then they can't be angrams
            return False
        
        countS, countT = {}, {} # ---> This is how you create HashMaps (HashSets are made woth "set()")

        for i in range(len(s)): # ---> "range()" only gets numbers, not what should be itereated over
            '''
                countS[s[i]] += 1 + countS[s[i]] ---> 
                Can't do this because if [countS[s[i]] doesn't exist we'd get a KeyValueError
            '''
            '''
                This get() function lets us bypass this by letting us set a default value if the value 
                doesn't exist
            '''
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)
        
        for character in countS:
            if countS[character] != countT.get(character, 0): # We again have to make sure to take care of the case when the key doesn't exist by using get()
                return False
        return True
        
        '''
            If the interview wanted a solution that has Space Complexity: O(1) what could you do?
            The simplest solution would be to sort the two strings by alphabetical order, and then check
            if after doing that, the two strings are equal
            ---> This is however completely dependant on what sorting algorithm you use
            Ex --->
            The shittier sorting algorithms can have Time Complexity: O(n^2)
            The better sorting algorithms have Time Complexity: O(n logn)
                ---> However, the space complexity with these better sorting algorithms can get iffy
                     Sometimes they can have Space Complexity: O(n) or if they're really optimized O(1)
                     It's best to just ask the interviewer about this to clear up any confusions
                     (Does sorting take up extra space?)

            How to do this? --->
                return sorted(s) == sorted(t) <--- Use Pythons built in sort function
        '''
