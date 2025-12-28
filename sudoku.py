#!/usr/bin/env python3
"""
sudoku.py
---------
Generates a Sudoku board with a specified number of pre-filled cells (between 10 and 30),
ensures validity of the initial setup, solves the board using backtracking, and reports
the total number of valid solutions.

Algorithm:
    - Generate a 9x9 grid with 10–30 valid random placements.
    - Use a backtracking algorithm to find all valid solutions.
    - Ensure placements never violate Sudoku constraints at generation time.

Author: Jose Rodriguez
Date:   07/12/2025
"""

import random
import copy
from typing import List

SIZE = 9
SUBGRID = 3
EMPTY = 0


def print_board(board: List[List[int]]) -> None:
    """
    Display the Sudoku board with '.' for empty cells.
    """
    for row in board:
        print(" ".join(str(num) if num != EMPTY else "." for num in row))
    print()


def is_valid(board: List[List[int]], row: int, col: int, num: int) -> bool:
    """
    Check if placing `num` at (row, col) is valid per Sudoku rules.

    Time Complexity: O(1) for fixed-size board
    Space Complexity: O(1)
    """
    if any(board[row][i] == num for i in range(SIZE)):
        return False
    if any(board[i][col] == num for i in range(SIZE)):
        return False

    start_row, start_col = SUBGRID * (row // SUBGRID), SUBGRID * (col // SUBGRID)
    for i in range(start_row, start_row + SUBGRID):
        for j in range(start_col, start_col + SUBGRID):
            if board[i][j] == num:
                return False

    return True


def solve(
    board: List[List[int]],
    row: int = 0,
    col: int = 0,
    count_solutions: bool = False
) -> int | bool:
    """
    Solve the Sudoku using backtracking.
    If `count_solutions` is True, return the number of solutions.
    Otherwise, return True when one solution is found.

    Time Complexity: O(9^n), where n is the number of empty cells
    Space Complexity: O(n) recursion stack
    """
    while row < SIZE and board[row][col] != EMPTY:
        col += 1
        if col == SIZE:
            row += 1
            col = 0
    if row == SIZE:
        return 1 if count_solutions else True

    solutions = 0
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            result = solve(board, row, col, count_solutions)
            if count_solutions:
                solutions += result
            elif result:
                return True
            board[row][col] = EMPTY

    return solutions if count_solutions else False


def generate_valid_board(prefill_count: int) -> List[List[int]]:
    """
    Create a valid Sudoku board with `prefill_count` cells filled at random positions.
    Ensures placements are legal and solvable.

    Time Complexity: O(prefill_count * 9^k) worst case for validation
    Space Complexity: O(1) board + O(n) for solving
    """
    if not (10 <= prefill_count <= 30):
        raise ValueError("Pre-filled count must be between 10 and 30.")

    board = [[EMPTY for _ in range(SIZE)] for _ in range(SIZE)]
    filled = 0
    attempts = 0

    while filled < prefill_count and attempts < 1000:
        row = random.randint(0, SIZE - 1)
        col = random.randint(0, SIZE - 1)
        num = random.randint(1, 9)

        if board[row][col] == EMPTY and is_valid(board, row, col, num):
            board[row][col] = num
            temp = copy.deepcopy(board)
            if solve(temp):
                filled += 1
            else:
                board[row][col] = EMPTY
        attempts += 1

    return board


def count_valid_solutions(board: List[List[int]]) -> int:
    """
    Count the number of valid solutions for a given Sudoku board.

    Time Complexity: Exponential in number of empty cells
    Space Complexity: O(n) recursion
    """
    print("Solving board to count total valid solutions...\n")
    board_copy = copy.deepcopy(board)
    return solve(board_copy, count_solutions=True)


def main() -> None:
    """
    Driver function: generate board, display it, and show total valid solutions.
    """
    print("Program started...\n")
    prefill_count = random.randint(10, 30)
    board = generate_valid_board(prefill_count)

    print(f"Generated Sudoku with {prefill_count} pre-filled cells:\n")
    print_board(board)

    total = count_valid_solutions(board)
    print(f"\nTotal valid solutions: {total}")


if __name__ == "__main__":
    main()
