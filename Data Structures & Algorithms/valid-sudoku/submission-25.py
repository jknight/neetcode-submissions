from collections import Counter
import re
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        print("--ROW-----")
        for i in range(9):
            row = board[i]
            s = Counter(c for c in row if c != '.')
            if any(count > 1 for count in s.values()):
                return False
                print("duplicate row:", s)

            print(s)
        print("\n--COL-----")
        for i in range(9):
            col = [row[i] for row in board]
            s = Counter(c for c in col if c != '.')
            if any(count > 1 for count in s.values()):
                return False
                print("duplicate col:", s)
            print(s)

        print("\n--BOX-----")
        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                box = [board[r + i][c + j] for i in range(3) for j in range(3)]
                s = Counter(val for val in box if val != '.')
                if any(count > 1 for count in s.values()):
                    return False

        print("\n-------")
        return True