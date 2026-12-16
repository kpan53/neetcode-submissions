'''
        My own solution, but not clean code and actually doesn't even work in all cases
            Ex: ")(" would return true here, but it should be false ---> The opening paranthese doesn't have a closing one
        The order matters (so even something like "({)}" is incorrect) 
        p, b, c = 0, 0, 0

        for char in s:
            if char == '(':
                p += 1
            elif char == '[':
                b += 1
            elif char == '{':
                c += 1
            elif char == ')':
                p -= 1
            elif char == ']':
                b -= 1
            elif char == '}':
                c -= 1
        
        return (p == 0 and b == 0 and c == 0)

        Note: When I say brackets I'm refering to all three ---> Paranthases, Brackets, and Curly Braces
        We can't start with a closing bracket ever
        We will always be getting rid of the top of the list 
            The most recent closing bracket will always be associated with the most recent opening bracket
                We know in all valid examples in the middle there will always be a pair of "[]"
                    Once we identify this and get rid of the pair it is also now true that the middle has to be "[]" again
                        This is why we are always popping from the top of the stack
        How can we match closing brackets with opening brackets?
            We use a HashMap
                Once we find a closing bracket we check the HashMap to get the correct bracket type
                    If that bracket type is at the top of the stack then we can get rid of the pair and continue (means we've got to "[]")
        We can return true if we end up with an empty list
        Time Complexity: O(n) ---> We run through the string once
        Space Complexity: O(n) ---> We create HashMap and Stack
'''
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = {")" : "(", "]" : "[", "}" : "{"}

        for char in s:
            if char in closeToOpen: # This checks if the current char is closing type
            # (stack[-1] gets most recent addition into a list)
                if stack and stack[-1] == closeToOpen[char]: # We have to make sure that the stack is not empty and that the value at the top of the stack matches
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char) # char is not a closing type so we just add it into our stack and continue
        
        return True if not stack else False



