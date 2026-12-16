from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        '''
        Row Check:
            We create a unique HashMap for every single row within the entire grid
                to track what numbers are within each row
                    ---> O(1) insert and O(1) lookup
        
        Column Check:
            We do the same this we did for rows, but instead for columns
        
        3x3 Grid Checks:
            Use a HashSet to create each 3x3 grid ---> Key: (row, column), Value: HashSet
                Imagine the whole 9x9 with is 3x3 by pieces
                    We will represent the first row of 3x3 grids with having the index 0
                    The second row of 3x3 grids will have the index 1
                    And finally the third would have an index of 2
                    We will do the same for the columns
                    The first column of 3x3 grids will be represented with the index 0 ...
                        We do this because then we can classify the actual coordinates of a number (say for example (0, 4) The 0th row and the 4th column) as being within
                        a broader row and column index (in the case of the example, would have been (0,1))
                            Integer division by 3 makes converting the specific (row, column) numbers very easy (ex: 0/3 = 0 and 4/3 = 1 ---> (0,1))
                            Another Example: (8,8) ---> 8/3 = 2 ---> (2,2) 
        '''
        columns = collections.defaultdict(set) #Dictionary/Map whose Key = the column number and the Value = the HashSet which contains all the numbers within that column
        rows = collections.defaultdict(set) #Dictionary/Map whose Key = the row number and the Value = the HashSet which contains all the numbers within that row
        grids = collections.defaultdict(set) # Key = (row/3, col/3), Value = HashSet of all the numbers within that grid

        for row in range(9):
            for col in range(9):
                if board[row][col] == ".": # This is an empty square
                    continue
                 # If the number we just landed on is already in the HashSet, then we know this is a duplicate
                if (board[row][col] in rows[row] or # This checks that for the row
                    board[row][col] in columns[col] or # # This checks that for the col
                    board[row][col] in grids[(row // 3, col // 3)]): # This checks that for the grid
                        return False
                columns[col].add(board[row][col])
                rows[row].add(board[row][col])
                grids[(row // 3, col // 3)].add(board[row][col])
        
        return True
            