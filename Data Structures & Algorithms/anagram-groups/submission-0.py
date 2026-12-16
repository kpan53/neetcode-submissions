from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # result = {} <--- This is fine, but if we use this we'd have to worry about "result[count]" not existing when we try to append to it below
        result = collections.defaultdict(list) # Mapping the characterCount of a string to a list of potential anagrams

        for str in strs:
            count = [0] * 26 # This represents the character count of a str in strs (a - z), this is what we'll be using as the key in the HashMap
            for char in str:
                '''
                    How can we figure out what index we need to be putting the character into though?
                        - We can convert the characters into their ASCII Values with lowercase a as the base
                            - Ex: If the character in str we are currently on is "c", using a's ASCII value as a base (we can create a random number for this ---> 80) then c's
                                  ASCII value would be 82. 82 - 80 gives us index of 2
                '''
                count[ord(char) - ord("a")] += 1 # This does the above

            # result[count].append(str) <--- We can't do this because arrays/lists can't be keys of a HashMap
            result[tuple(count)].append(str) # So we change the count array/list to a tuple since tuples are non-mutable
        
        return list(result.values()) # <--- result is a defaultdict object so returning it without encapsulating it in "list()" would return a type that doesn't math the expected output