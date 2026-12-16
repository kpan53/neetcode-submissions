'''
First Way:
    Take the string, get rid of all non alpha-numeric characters 
        Alpha-Numeric = (A-Z), (a-z), (0,9)
        So no spaces, commas, colons, etc. will matter when checking if a string is a palindrome
    We then reverse this string and check if the same backwards and forwards

newStr = ""

for char in s:
    if char.isalnum(): # Checks if the character is alhpa-numerical
        newStr += char.lower() # If it is add it into newStr as a lowercase if its a letter
return newStr == newStr[::-1]
'''

'''
Second Way:
    Using pointers we can put a pointer at the start and end of a string and make sure the characters are the same
    Two Cases:
        The left pointer and right pointer meet at the middle
        The left pointer and right pointer "pass" each other
            In both cases we know that we are done checking if the string is a Palindrome or not
    
    Unlike in the first way, imagine we aren't able to use the built in function that checks whether a character is alpha-numerical or not
        ".isalnum()". How can we check if the character is alpha-numerical or not?
            By using ASCII values!
                You don't need to know the ASCII values themselves, just rember that their contiguous so can easily be checked like in alphaNum using "ord()"
                    Character : ASCII Value
                    0 : 48
                    9 : 57
                    A : 65
                    Z : 90
                    a : 97
                    z : 122
    Also note that one other benfit of this method is that it uses O(1) space, unlike the first solution where we created a HashSet (O(n))
'''

class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0 , len(s) - 1

        while(left < right): # This checks both whether the pointers have passed each other or are at the same position
            while left < right and not self.alphaNum(s[left]): # We check left < right so that we don't get out of bounds errors and if the left pointers char is alphNum
                left += 1
            
            while right > left and not self.alphaNum(s[right]): # Same idea as above, we also have to check the same for the right pointer
                right -= 1

            if (s[left].lower() != s[right].lower()):
                return False
            left, right = left + 1, right - 1
        return True

    def alphaNum(self, char):
        return (ord('A') <= ord(char) <= ord('Z') or # Checks if char is in between A-Z
                ord('a') <= ord(char) <= ord('z') or # Checks if char is in between a-z
                ord('0') <= ord(char) <= ord('9')) # Checks if char is in between 0-9



















