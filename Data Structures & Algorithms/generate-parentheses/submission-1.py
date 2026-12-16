'''
Think of holding what paranthese type it is in a stack, where you know the max number of opening and closing paranthesis you can have 
    Ex: n = 3 ---> You know you can't start with a close paranthese at this point
        We keep track of number of open and closed paranthesis in the variables "open" and "close"
        The first paranthese will always be a "(" and open = 1 while close still equals 0
        Then it could be either a "(" or ")"
            If its "(" ---> Then open = 2 and close = 0,
                Then if it's ")" we know thats fine because close < open still 

To try and explain the code below:
    Imagine n = 2, the recusrion would look like this
        stack = ["("] ---> stack = ["(", "("] ---> We know now that we can't add any more open paranthesis so we go to the second if statement
        stack = ["(", "(", ")"] ---> is closedN < openN ; YES ---> so we add another closed paranthese ---> stack = ["(", "(", ")", ")"]
        Now closedN == openN == n we join the charachters together then add this into result
        We then would keep popping all the way back to stack = ["("] and then the algorithm would attempt to add a ")" to get stack = ["(", ")"] and then go from there
'''


class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        result = []

        def backtrack(openN, closedN): # We us recursion to solve this, when you write a method within a method, it has access to the outer methods variables
            if openN == closedN == n:
                result.append("".join(stack)) # Creates the string that we add into results
                return
            # Will enter one of these cases depending on the conditions
                # Once we backtrack out of the first full iteration (say n = 2, then the first iteration would result in "(())") we get to the case where closedN < openN
                    # This lets us try all the different combinations and not just "(())"
            if openN < n:
                stack.append("(")
                backtrack(openN + 1, closedN)
                stack.pop()
            
            if closedN < openN: 
                stack.append(")")
                backtrack(openN, closedN + 1)
                stack.pop()
        
        backtrack (0, 0)
        return result



        
        