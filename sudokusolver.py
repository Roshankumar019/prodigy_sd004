import tkinter as tk
from tkinter import messagebox

# Backtracking Sudoku Solver
def solve_sudoku(board):
    empty = find_empty(board)
    if not empty:
        return True
    row, col = empty

    for num in range(1, 10):
        if is_valid(board, num, row, col):
            board[row][col] = num
            if solve_sudoku(board):
                return True
            board[row][col] = 0
    return False

def is_valid(board, num, row, col):
    # Row
    for i in range(9):
        if board[row][i] == num:
            return False

    # Column
    for i in range(9):
        if board[i][col] == num:
            return False

    # 3x3 Box
    box_x = col // 3
    box_y = row // 3

    for i in range(box_y*3, box_y*3 + 3):
        for j in range(box_x*3, box_x*3 + 3):
            if board[i][j] == num:
                return False

    return True

def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j
    return None

# GUI Setup
class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver - Prodigy Infotech Task 04")
        self.entries = [[None for _ in range(9)] for _ in range(9)]

        for i in range(9):
            for j in range(9):
                entry = tk.Entry(root, width=3, font=('Arial', 18), justify='center')
                entry.grid(row=i, column=j, padx=3, pady=3)
                self.entries[i][j] = entry

        solve_button = tk.Button(root, text="Solve", command=self.solve)
        solve_button.grid(row=9, column=3, columnspan=3, pady=10)

    def solve(self):
        board = []
        try:
            for i in range(9):
                row = []
                for j in range(9):
                    val = self.entries[i][j].get()
                    row.append(int(val) if val else 0)
                board.append(row)

            if solve_sudoku(board):
                for i in range(9):
                    for j in range(9):
                        self.entries[i][j].delete(0, tk.END)
                        self.entries[i][j].insert(0, str(board[i][j]))
            else:
                messagebox.showerror("No Solution", "This Sudoku puzzle has no solution.")
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter only numbers between 1 and 9.")

# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    root.mainloop()
