class Solution:
    def is_safe(
        self,
        board: list[str],
        row: int,
        col: int,
        n: int
    ) -> bool:
        """Horizontal."""
        for j in range(n):
            if board[row][j] == "Q":
                return False
        
        """Vertical."""
        for i in range(n):
            if board[i][col] == "Q":
                return False
        
        """Upper - Left Diagonal."""
        for i, j in zip(range(row - 1, -1, -1), range(col - 1, -1, -1)):
            if board[i][j] == "Q":
                return False
            
        """Upper - Right Diagonal."""
        for i, j in zip(range(row - 1, -1, -1), range(col + 1, n)):
            if board[i][j] == "Q":
                return False
            
        """Lower - Left Diagonal."""
        for i, j in zip(range(row + 1, n), range(col - 1, -1, -1)):
            if board[i][j] == "Q":
                return False
            
        """Lower - Right Diagonal."""
        for i, j in zip(range(row + 1, n), range(col + 1, n)):
            if board[i][j] == "Q":
                return False
        
        return True
    
    
    def n_queens(
        self,
        board: list[str],
        row: int,
        n: int,
        ans: list
    ):
        if row == n:
            ans.append(["".join(r) for r in board])
            return
        
        for i in range(n):
            if self.is_safe(board, row, i, n):
                board[row][i] = "Q"
                self.n_queens(board, row + 1, n, ans)
                board[row][i] = "."
    
    
    def solveNQueens(self, n: int) -> list[list[str]]:
        board = [["."] * n for _ in range(n)]
        ans: list[list[str]] = []
        
        self.n_queens(board, 0, n, ans)

        return ans
        