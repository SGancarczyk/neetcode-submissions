class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        """
        once again ill try to first explain my thinking path then code.

        i cant easily use mathematical python expressions cause there are dotsi n board and it contain strings 

        first brute force:
        i will use dict to count eveery digit
        i could go first through all the rows, check if each index is dot, if not then use if int(item) in counter: return false else counter[item] = 1

        this would already be n square complexity but its acceptable

        then i go through all the columns exacly the same way

        finally i would go through all the thirds - by for i in range(0, 9, 3) so the step would be 3 and also square complexity
        
        
        
        """

        appear = {}

        # check if rows are valid
        for i in range(9):
            for j in range(9):

                if board[i][j] == ".":
                    continue

                if board[i][j] in appear:
                    return False
                appear[board[i][j]] = 1
            
            appear.clear()
        
        # check if columns are valid
        for i in range(9):
            for j in range(9):

                if board[j][i] == ".":
                    continue

                if board[j][i] in appear:
                    return False
                appear[board[j][i]] = 1

            appear.clear()


        # check every sub-box
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                appear[board[i][j]] = appear.get(board[i][j], 0) + 1           
                appear[board[i][j+1]] = appear.get(board[i][j+1], 0) + 1
                appear[board[i][j+2]] = appear.get(board[i][j+2], 0) + 1
                appear[board[i+1][j]] = appear.get(board[i+1][j], 0) + 1
                appear[board[i+1][j+1]] = appear.get(board[i+1][j+1], 0) + 1
                appear[board[i+1][j+2]] = appear.get(board[i+1][j+2], 0) + 1
                appear[board[i+2][j]] = appear.get(board[i+2][j], 0) + 1
                appear[board[i+2][j+1]] = appear.get(board[i+2][j+1], 0) + 1
                appear[board[i+2][j+2]] = appear.get(board[i+2][j+2], 0) + 1
                appear["."] = 0
                print(appear)
                if max(appear.values()) > 1:
                    return False

                appear.clear()
            
        return True





