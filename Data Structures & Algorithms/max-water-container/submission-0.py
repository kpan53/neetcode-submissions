class Solution:

    '''
    Brute Force:
        We try every single combination of a container that we can make and then choose the max
        We start with the left pointer at the first height, then keep moving the right pointer to the right
            There will be a bottle neck of the smallest height between the left pointer and the right pointer
                (smallest height between left and right pointer ---> Height) * (whatever index we are on ---> Width)
            After checking all of the right pointers we then move the left pointer to the left one and check again
        Time Complexity: O(n^2)

        
        ### BRUTE FORCE METHOD ###
        result = 0

        for left in range(len(heights)):
            for right in range(left + 1, len(heights)):
                area = (right - left) * (min(heights[left], heights[right]))
                result = max(result, area)
        
        return result

    Linear Time Solution:
        We create two pointers left and right. Left starts at the beginning and right starts at the end
            This initially makes sense to do because it immeditaely maximizes the width that we are working with
        How do we know which pointer to move between left and right?
            It makes sense to move the pointer that is lesser in height so that the other pointer stays at a higher height
    '''
    def maxArea(self, heights: List[int]) -> int:
        result = 0
        left, right = 0, len(heights) - 1

        while (left < right):
            area = (right - left) * (min(heights[left], heights[right]))
            result = max(result, area)

            if heights[left] < heights[right]: # If the left pointers heights is less than the right pointers height, move the left pointer
                left += 1
            else:
                right -= 1 # We can just simply say this because this covers both when left is greater or if they are equal in height. So we don't need below
            '''
            elif heights[left] > heights[right]:
                right -= 1
            else:
                right -= 1
            '''
        return result








