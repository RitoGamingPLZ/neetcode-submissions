class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        

        cols = [set() for _ in range(9)]
        rows = [set() for _ in range(9)]
        squares = [[set() for _ in range(3)] for _ in range(3)]

        # def convertToboxID(ridx, cidx):
        #     return ((ridx + 1) // 3, (cidx + 1) // 3)


        for ridx, row in enumerate(board):
            for cidx, num in enumerate(row):
                if num == '.':
                    continue
                
                if (
                    num in rows[ridx] or
                    num in cols[cidx] or
                    num in squares[ridx // 3][cidx // 3]
                ):
                    return False
                rows[ridx].add(num)
                cols[cidx].add(num)
                squares[ridx // 3][cidx // 3].add(num)
                
        return True

