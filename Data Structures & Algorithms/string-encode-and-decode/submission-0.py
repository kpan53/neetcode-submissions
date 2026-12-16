class Solution:

    '''
    The identifier here for the decode method will be a number followed by a pound
        Ex: ["chu", "mami"] ---> "3#chu4#mami"
    Imagine this though ---> ["chu", "5#mami"]
        This won't cause issues because after we encode it to this ---> "3#chu6#5#mami" the first 6#
        let's us know that that the 5# is part of the string and not a delimiter since a length of 6 hasn't been passed yet
    '''
    def encode(self, strs: List[str]) -> str:
        result = ""
        for s in strs:
            result += str(len(s)) + "#" + s
        return result


    '''

    '''
    def decode(self, s: str) -> List[str]:
        result = []
        i = 0 # Holds what position we are it within the input string

        while i < len(s):
            j = i
            while s[j] != "#": # While the character in str at j is not equal to "#" we need to keep going
                j += 1
            length = int(s[i:j]) # This "pulls" out the number from the encoded string, we now know how long the first string will be   
            result.append(s[j + 1 : j + 1 + length])  # Note that j will always be where the "#" delimiter is, so "j + 1" is the first character of the string that should be added in "results"
            i = j + 1 + length # Updates the pointer to after the string we just added
        return result


