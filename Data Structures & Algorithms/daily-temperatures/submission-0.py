'''
We create a stack that holds the current temperature, once we find a value greater than that temperature, we can pop it from the stack
    WE need to keep track of the indecies while doing this so that we can get the number of days until warmer temps appeared

They way we are keeping track of the stack is called a ---> Monotonic Decreasing Stack
    This is because the stack will always be in decreasing order the way we add values onto the stack (Ex: 5,3,2,1)

Note that popping from the stack does not change the index position of other numbers
    Ex: If you had a list [1, 2]
    Then you pop from that list
        2 is still at index 1
        So when you add another number it doesn't replace index 1
'''


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = [] # Contains a pair of value [temp, index]

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]: # While the stack is not empty and the current temp is greater than the last temp added to the stack
                stackTemp, stackIndex = stack.pop() # Hold the temp and index variables of the last pop
                result[stackIndex] = i - stackIndex # Calculate the index ---> i is the current index and stackIndex holds the last index we popped from
            
            stack.append([t, i]) # The above while loop may or may not run depending on the conditional, once we finish with that we must add the temp and index to the stack
        
        return result
        