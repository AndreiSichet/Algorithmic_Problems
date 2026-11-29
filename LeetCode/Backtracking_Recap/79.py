class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows=len(board)
        cols=len(board[0])
        directions=[(0,1),(0,-1),(1,0),(-1,0)]
        visited=set()
        def backtrack(r,c,i):
            if r<0 or r>=rows or c<0 or c>=cols:
                return False
            if board[r][c]!=word[i]:
                return False
            if (r,c) in visited:
                return False
            if i==len(word)-1:
                return True
            visited.add((r,c))
            for dr,dc in directions:
                if backtrack(r+dr,c+dc,i+1):
                    return True
            visited.remove((r,c))
        for r in range(rows):
            for c in range(cols):
                if backtrack(r,c,0):
                    return True
        return False
        