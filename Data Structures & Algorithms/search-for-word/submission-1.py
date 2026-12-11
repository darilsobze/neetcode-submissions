class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        path=[]
        

        def go(r,c,start):
            DIRS = [(0,-1), (0,1), (1,0), (-1,0)]
            if start == len(word):
                return True
            if r < 0 or r>= len(board) or c < 0 or c>= len(board[0]) or board[r][c] != word[start]:
                return False
            
            saved= board[r][c]
            board[r][c] = "#"
            found =False
            for dr , dc in DIRS:
                if go(r+dr,c+dc,start+1):
                    found=True
                    break
            board[r][c] = saved
            return found

        for r in range(len(board)):
            for c in range(len(board[0])):
                if go(r,c,0):
                    return True
        return False
            
