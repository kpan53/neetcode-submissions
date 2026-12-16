'''
In the first example, the output is 8 because of the 7, 2, 2, 4 sequence at the end of the array
    the max height possible throughout this width is 2 and the width has a length of 4 ---> 4 * 2 = 8

WE can figure out the boundaries of the areas by creating a stack that keeps track of the heights in ascending order
    WE keep adding to the height until a height that is less than the last added height shows up
        In this case we can figure out the boundaries at this point ---> compute the area ---> keep popping from stack until the current hegiht <= the top of the stack


The stack will contain both the index at the height at that index
In Example 1 we'd start with stack = [[0, 7]] we then would move onto the next height 1 we see that 1 < 7
    This means that we know that the [0,7] can't extend any furhter to the right
        So we should calculate the maxArea for this rectangle and store it
            We then pop the [0,7] from the stack and the height of 1 
                What should we store the index of this height at?
                    It makes sense to store the index as being 0 even though it's actually 1
                        This is because we know that the rectange at a height of 1 can be extended to the left since we just recently popped from it
                            This accounts for the width to the left when we subtract indecies 
        
        When you go thorugh the entire list and still have elements left over in your stack
            that means those poistions extends all the way through to the end of the histogram

    Time Complexity: O(n) ---> We only go through the array once and the add values and pop values once
    Space Complexity: O(n) ---> We created a stack that potentially could be the size of the input array
'''


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # pair: (index, height)
        maxArea = 0

        for i, h in enumerate(heights):
            start = i # We don't know if we can extend backwards immediately so we set it to i first
            while stack and stack[-1][1] > h:
                index, height = stack.pop() # Stores the index and height of the popped value
                maxArea = max(maxArea, height * (i - index))
                start = index # Makes the start the index of the last popped value (so when we append below the index goes as left as it can)
            
            stack.append((start, h))
        
        # If there are still heights left within the stack array (these are the heights that reach all the way to the end of the array)
        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i)) # Since we know we these values reach the end of the histogram we can just use "len(heights)"

        return maxArea

