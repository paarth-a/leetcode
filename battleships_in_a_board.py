class Solution:
    def countBattleshipsBruteForce(self, board: List[List[str]]) -> int:
        def dfs(i,j,visited,board):
            if (i,j) in visited:
                return
            if i>=len(board) or i<0 or j<0 or j>=len(board[i]):
                return

            visited.add((i,j))
            if board[i][j]=='X':
                dfs(i+1,j,visited,board)
                dfs(i,j+1,visited,board)
                dfs(i-1,j,visited,board)
                dfs(i,j-1,visited,board)


        ctr = 0
        visited =set()
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j]=='X' and (i,j) not in visited:
                    ctr+=1
                    dfs(i,j,visited,board)

        return ctr

    def countBattleships(self, board: List[List[str]]) -> int:

        ctr = 0

        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j]=='X' and ((i>0 and board[i-1][j]!='X') or i==0) and (j==0 or (j>0 and board[i][j-1]!="X")):
                    ctr+=1

        return ctr

