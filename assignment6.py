def print_grid(grid):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - -")
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("| ", end="")
            if j == 8:
                print(grid[i][j])
            else:
                print(str(grid[i][j]) + " ", end="")


def is_valid(grid, row, col, num):
    # Check row
    if num in grid[row]:
        return False

    # Check column
    if num in [grid[i][col] for i in range(9)]:
        return False

    # Check 3x3 box
    box_row, box_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if grid[i][j] == num:
                return False

    return True


def find_empty(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return (i, j)
    return None


def solve(grid):
    empty = find_empty(grid)

    # No empty cells left — puzzle is solved!
    if not empty:
        return True

    row, col = empty

    for num in range(1, 10):
        if is_valid(grid, row, col, num):
            grid[row][col] = num          # Place the number

            if solve(grid):               # Recurse
                return True

            grid[row][col] = 0            # Backtrack

    return False  # Trigger backtracking


def is_valid_puzzle(grid):
    if len(grid) != 9:
        return False
    for row in grid:
        if len(row) != 9:
            return False
        for val in row:
            if not (0 <= val <= 9):
                return False
    return True


def run_test(label, grid):
    print(f"\n{'='*45}")
    print(f"  TEST: {label}")
    print('='*45)

    if not is_valid_puzzle(grid):
        print("ERROR: Invalid puzzle format.")
        return

    # Work on a copy so original is preserved
    puzzle_copy = [row[:] for row in grid]

    if solve(puzzle_copy):
        print("\nSolution:")
        print_grid(puzzle_copy)
    else:
        print("\nResult: No solution exists for this puzzle.")

#  Test Cases

# 1. Easy puzzle
easy = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

# 2. Hard puzzle
hard = [
    [8, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 3, 6, 0, 0, 0, 0, 0],
    [0, 7, 0, 0, 9, 0, 2, 0, 0],
    [0, 5, 0, 0, 0, 7, 0, 0, 0],
    [0, 0, 0, 0, 4, 5, 7, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 3, 0],
    [0, 0, 1, 0, 0, 0, 0, 6, 8],
    [0, 0, 8, 5, 0, 0, 0, 1, 0],
    [0, 9, 0, 0, 0, 0, 4, 0, 0],
]

# 3. Already solved puzzle
solved = [
    [5, 3, 4, 6, 7, 8, 9, 1, 2],
    [6, 7, 2, 1, 9, 5, 3, 4, 8],
    [1, 9, 8, 3, 4, 2, 5, 6, 7],
    [8, 5, 9, 7, 6, 1, 4, 2, 3],
    [4, 2, 6, 8, 5, 3, 7, 9, 1],
    [7, 1, 3, 9, 2, 4, 8, 5, 6],
    [9, 6, 1, 5, 3, 7, 2, 8, 4],
    [2, 8, 7, 4, 1, 9, 6, 3, 5],
    [3, 4, 5, 2, 8, 6, 1, 7, 9],
]

# 4. Unsolvable puzzle (two 5s in the same row)
unsolvable = [
    [5, 5, 0, 0, 7, 0, 0, 0, 0],  # ← conflict: two 5s in row 0
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

# 5. Empty puzzle (all zeros — valid, has many solutions)
empty_puzzle = [[0]*9 for _ in range(9)]


run_test("Easy Puzzle", easy)
run_test("Hard Puzzle", hard)
run_test("Already Solved", solved)
run_test("Unsolvable Puzzle", unsolvable)
run_test("Empty Puzzle (finds one valid solution)", empty_puzzle)