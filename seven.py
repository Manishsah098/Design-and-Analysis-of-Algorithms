
N_QUEENS(board, row, n): 
  IF row = n: 
    RECORD_SOLUTION(board) 
    RETURN 
  FOR col ← 0 TO n-1: 
    IF IS_SAFE(board, row, col, n): 
      board[row] ← col       // Place queen 
      N_QUEENS(board, row+1, n)  // Recurse 
      board[row] ← -1        // Backtrack 
  
IS_SAFE(board, row, col, n): 
  FOR prev_row ← 0 TO row-1: 
    placed_col ← board[prev_row] 
    IF placed_col = col: RETURN False         // Same column 
    IF |prev_row - row| = |placed_col - col|: // Same diagonal 
      RETURN False 
  RETURN True 
 

def is_safe(board, row, col): 
    for prev_row in range(row): 
        placed = board[prev_row] 
        if placed == col:  # Same column 
            return False 
        if abs(prev_row - row) == abs(placed - col):  # Diagonal 
            return False 
    return True 
  
def solve_n_queens(n): 
    board     = [-1] * n 
    solutions = [] 
    backtrack_count = [0] 
  
    def backtrack(row): 
        if row == n: 
            solutions.append(board[:]) 
            return 
        for col in range(n): 
            if is_safe(board, row, col): 
                board[row] = col 
                backtrack(row + 1) 
                board[row] = -1  # Undo 
                backtrack_count[0] += 1 
  
    backtrack(0) 
    return solutions, backtrack_count[0] 
  
def display_board(solution, n): 
    print('  +' + '---+' * n) 
    for row in range(n): 
        print('  |', end='') 
        for col in range(n): 
            if solution[row] == col: 
                print(' Q |', end='') 
            else: 
                print(' . |', end='') 
        print() 
        print('  +' + '---+' * n) 
  
# --- Solve for N=4 (show all) and N=8 (count only) --- 
for n in [4, 6, 8]: 
    solutions, backtracks = solve_n_queens(n) 
    print(f'N={n}: {len(solutions)} solutions, {backtracks} backtracks') 
    if n == 4: 
        print(f'\n  All solutions for {n}-Queens:') 
        for i, sol in enumerate(solutions, 1): 
            print(f'\n  Solution {i}: {sol}') 
            display_board(sol, n) 