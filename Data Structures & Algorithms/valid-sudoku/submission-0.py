class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        boardQuad = {
            (0, 0): set(), 
            (0, 1): set(), 
            (0, 2): set(), 
            (1, 0): set(), 
            (1, 1): set(), 
            (1, 2): set(), 
            (2, 0): set(), 
            (2, 1): set(), 
            (2, 2): set()
        }

        for i in range(9):
            # check no dups in rows and columns
            
            row = set()
            col = set()
            for j in range(9):

                is_valid_coord = lambda x: (
                    (x != ".")
                    and (1 <= int(x) <= 9)
                )

                if is_valid_coord(board[i][j]):

                    quadX, quadY = i // 3, j // 3

                    if board[i][j] in boardQuad[quadX, quadY]:
                        return False

                    boardQuad[quadX, quadY].add(board[i][j])

                    if board[i][j] in row:
                        return False

                    row.add(board[i][j])
                
                if is_valid_coord(board[j][i]):
                    
                    if board[j][i] in col:
                        return False

                    col.add(board[j][i])

        return True
