import tkinter as tk
import random
from random import randint


def _gen():
    base = 3
    side = base*base

    # pattern for a baseline valid solution
    def pattern(row , column ):
        return (base*(row % base)+row//base+column) % side
    # randomize rows, columns and numbers (of valid base pattern)
    # بياخد ليست ويعيد ترتبها بعشوائيه
    def shuffle(theList):
        return random.sample(theList, len(theList))

    rBase = range(base) # [0, 1, 2]
    rows = [grid*base + row for grid in shuffle(rBase) for row in shuffle(rBase)]
    # for row in shuffle(rBase):
    #     for grid in shuffle(rBase):
    #         print(grid*base + row)
    cols = [grid*base + column for grid in shuffle(rBase) for column in shuffle(rBase)]
    # for column in shuffle(rBase):
    #     for grid in shuffle(rBase):
    #         print(grid*base + column)
    nums = shuffle(range(1, base*base+1)) # [3, 8, 4, 6, 9, 2, 1, 5, 7]

    # produce board using randomized baseline pattern
    board = [[nums[pattern(r, c)] for c in cols] for r in rows]
    # ليست من ٩ ليستات كل ليست بتحتوي علي ارقام من ١ ل ٩

    return board

def isinRange(board):
    N = 9
    for i in range(0, N):
        for j in range(0, N):
            if (board[i][j] <= 0) or (board[i][j] > 9):
                return False
    return True

# Function to check if the solution of sudoku puzzle is valid or not
def is_valid_sudoku(grid):
    # Check each row
    for row in grid:
        if not is_valid_unit(row):
            return False

    # Check each column
    for col in zip(*grid):
        if not is_valid_unit(col):
            return False

    # Check each 3x3 subgrid
    for i in (0, 3, 6):
        for j in (0, 3, 6):
            unit = [grid[x][y] for x in range(i, i + 3) for y in range(j, j + 3)]
            if not is_valid_unit(unit):
                return False
    return True

def is_valid_unit(unit):
    unit = [i for i in unit if i != 0]
    return len(unit) == len(set(unit))

def is_num_valid(puzzle, i, j, num):
    # Check the row
    for k in range(9):
        if puzzle[i][k] == num:
            return False

    # Check the column
    for k in range(9):
        if puzzle[k][j] == num:
            return False

    # Check the 3x3 subgrid
    row_start = i // 3 * 3
    col_start = j // 3 * 3
    for k in range(3):
        for l in range(3):
            if puzzle[row_start + k][col_start + l] == num:
                return False
    return True


class ondjrSudoku:
    def __init__(self, master):
        self.master = master
        self.master.title("ondjr - Sudoku")
        self.master.resizable(False, False)
        self.grid = [[None for _ in range(9)] for _ in range(9)]
        self.generated_list = []
        self.default_color = "#fdbbd2"
        self.grid_clicked_color = "#fdbbd2"
        self.grid_affected_color = "#ffffff"
        self.grid_unaffected_color = "#f3e2ea"
        self.generated_color = "#f3e2ea"
        self.fg_white = "white"
        self.fg_black = "black"
        self.grid_clicked = None
        self.buttons_can_be_clicked = True
        self._create_grid()
        self._buttons()

    def _create_grid(self):
        # Create the grid
        self.grid = []
        for i in range(9):
            row = []
            for j in range(9):
                entry = tk.Entry(
                    width=3,
                    font=("Helvetica", 30),
                    justify="center",
                    bd=1,
                    relief=tk.RIDGE,
                )
                entry.grid(row=i, column=j, padx=1, pady=1)
                row.append(entry)
                entry.config(bg=self.default_color)
                entry.config(fg=self.fg_black)
            self.grid.append(row)

    def _buttons(self):
        # Create "Solve" button
        self.solve_button = tk.Button(
            self.master,
            text="Solve",
            command=self.solve,
            bg="#afe3ac",
            fg="white",
            width=13,
        )
        self.solve_button.grid(row=9, column=0, columnspan=2)

        # create generate button
        self.generate_button = tk.Button(
            self.master,
            text="Generate",
            command=lambda: self.generate(),
            bg="#e3ace0",
            fg="white",
            width=13,
        )
        self.generate_button.grid(row=9, column=3, columnspan=2)

        # create clear button with background color RED
        self.clear_button = tk.Button(
            self.master,
            text="Clear",
            command=self.clear,
            bg="#e09292",
            fg="white",
            width=12,
        )
        self.clear_button.grid(row=9, column=7, columnspan=2)

    def solve(self):

        puzzle = [[0 for _ in range(9)] for _ in range(9)]
        for i in range(9):
            for j in range(9):
                try:
                    puzzle[i][j] = int(self.grid[i][j].get())
                except ValueError:
                    pass

        if is_valid_sudoku(puzzle):
            if self.backtrack(puzzle):
                for i in range(9):
                    for j in range(9):
                        self.grid[i][j].delete(0, tk.END)
                        self.grid[i][j].insert(0, puzzle[i][j])
                        self.master.update()
            else:
                print("Error", "No solution exists")
        else:
            print("Error", "Invalid Sudoku")

    def backtrack(self, puzzle):
        for i in range(9):
            for j in range(9):
                if puzzle[i][j] == 0:
                    for num in range(1, 10):
                        if is_num_valid(puzzle, i, j, num):
                            puzzle[i][j] = num
                            if self.backtrack(puzzle):
                                return True
                            puzzle[i][j] = 0
                    return False
        return True

    def generate(self):
        board = _gen()
        for i in range(9):
            for j in range(9):
                self.grid[i][j].delete(0, tk.END)
                self.grid[i][j].insert(0, board[i][j])
                self.grid[i][j].config(bg="white")
        for i in range(9):
            for j in range(9):
                if randint(0, 1) != 1:
                    self.grid[i][j].delete(0, tk.END)
                    self.grid[i][j].config(bg=self.generated_color)
                    self.generated_list.append((i, j))

    def clear(self):
        for i in range(9):
            for j in range(9):
                self.grid[i][j].delete(0, tk.END)
                self.grid[i][j].config(bg=self.default_color)

if __name__ == "__main__":
    root = tk.Tk()
    app = ondjrSudoku(root)
    root.mainloop()
