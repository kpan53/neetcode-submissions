'''
We do a binary search to find which row we want to go into in the first place ---> Time Complexity: logm
    Once we find which row the target ranges into, we perform a binary search on that role ---> Time Complexity: logm + logn
'''

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])

        topP, botP = 0, rows - 1 # Creates the pointers to find which row we need to do binary search on to find target
        while topP <= botP:
            row = (topP + botP) // 2
            if target > matrix[row][-1]: # We check if the target value is greater than the largest value in current row
                topP = row + 1 # If it is than we need to move to move the bottom pointer to the higher values (This means moving the top pointer down)
            elif target < matrix[row][0]:
                botP = row - 1
            else: # If we hit this, that means that the target value should exist in the current row if it exists at all
                break
        
        '''
        There is also a chance that we don't break out from the above while loop, but we instead meet the condition that topP is now greater than botP
            This would mean that the binary search pointers crossed each other without finding a row that the target would fall into
                In this case we know that we can immediately return False
        '''
        if not (topP <= botP):
            return False
        
        row = (topP + botP) // 2 # We re-calculate the row that the target should be in
        leftP, rightP = 0, cols - 1 # We create the pointers that will do binary search

        while leftP <= rightP: # Binary search is perfromed on the row
            midP = (leftP + rightP) // 2
            if target > matrix[row][midP]:
                leftP = midP + 1
            elif target < matrix[row][midP]:
                rightP = midP - 1
            else:
                return True
        
        return False # If we reach this return that means that the only row that could've held target, didn't




        