'''
Anytime we hit an operand, we are guaranteed too have at least two previous values that are integers and need the operand to be performed on
    Ex: 2,1,+,3,* ---> Once we hit the "+" we can replace that position with the operand performed on the two previous numbers
        This guarantees that the next time you hit an operand, there will also be two integers to work with
            We don't exactly do this in the code though
                The idea in the code is that we add ints onto a stack, then once we hit an operand, perform the operand and then remove the last two value from the stack
                    replaced with the operand performed
            Our stack will always end up with one value, which is the result of all the operands being performed
    Time Complexity: O(n) ---> Readiong through input string, adding vals to the stack, and removing it at most once each
    Space Complexity: O(n) ---> We create a stack
'''

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for token in tokens:
            if token == '+':
                stack.append(stack.pop() + stack.pop())
            elif token == '-': # The order that we pop in like in + is not the same order that we want to be popping for subtract and divide
               first, second = stack.pop(), stack.pop()    
               stack.append(second - first)            
            elif token == '*':
                stack.append(stack.pop() * stack.pop())
            elif token == '/':
               first, second = stack.pop(), stack.pop()    
               # By default Pyhton rounds down and not to 0, but if we declare the intergers as ints while we divide, Pyhton switches its behavior to rounding to 0
               stack.append(int(second / first)) 
            else: # If not any of the above, then we know the current token is a number
                stack.append(int(token)) 
        return stack[0]