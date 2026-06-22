#!/usr/bin/env python3
"""
Terminal Tic-Tac-Toe vs unbeatable AI.

Author: ChatGPT
Python: 3.9+
"""

from __future__ import annotations
from typing import List, Optional, Tuple

PLAYER_HUMAN = "X"
PLAYER_AI = "O"
EMPTY = " "


class TicTacToe:
    """Game state and logic for Tic-Tac-Toe."""

    def __init__(self) -> None:
        self.board: List[str] = [EMPTY] * 9

    def display(self) -> None:
        """Print the board."""
        print()
        for i in range(0, 9, 3):
            print(f" {self.board[i]} | {self.board[i+1]} | {self.board[i+2]} ")
            if i < 6:
                print("---+---+---")
        print()

    def available_moves(self) -> List[int]:
        """Return list of empty positions."""
        return [i for i, cell in enumerate(self.board) if cell == EMPTY]

    def make_move(self, index: int, player: str) -> bool:
        """Place a marker if the spot is empty."""
        if self.board[index] == EMPTY:
            self.board[index] = player
            return True
        return False

    def winner(self) -> Optional[str]:
        """Return winner symbol or None."""
        lines = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
            (0, 4, 8), (2, 4, 6),             # diagonals
        ]

        for a, b, c in lines:
            if self.board[a] == self.board[b] == self.board[c] != EMPTY:
                return self.board[a]
        return None

    def is_full(self) -> bool:
        return EMPTY not in self.board


def minimax(game: TicTacToe, maximizing: bool) -> Tuple[int, Optional[int]]:
    """
    Minimax algorithm.
    Returns (score, move_index).
    """
    winner = game.winner()
    if winner == PLAYER_AI:
        return 1, None
    if winner == PLAYER_HUMAN:
        return -1, None
    if game.is_full():
        return 0, None

    best_move: Optional[int] = None

    if maximizing:
        best_score = -float("inf")
        for move in game.available_moves():
            game.board[move] = PLAYER_AI
            score, _ = minimax(game, False)
            game.board[move] = EMPTY
            if score > best_score:
                best_score = score
                best_move = move
        return best_score, best_move
    else:
        best_score = float("inf")
        for move in game.available_moves():
            game.board[move] = PLAYER_HUMAN
            score, _ = minimax(game, True)
            game.board[move] = EMPTY
            if score < best_score:
                best_score = score
                best_move = move
        return best_score, best_move


def get_human_move(game: TicTacToe) -> int:
    """Prompt player for valid move."""
    while True:
        try:
            choice = int(input("Choose position (1-9): ")) - 1
            if choice in game.available_moves():
                return choice
            print("Spot taken or invalid.")
        except ValueError:
            print("Enter a number 1-9.")


def main() -> None:
    """Game loop."""
    game = TicTacToe()
    current_player = PLAYER_HUMAN

    print("Welcome to Tic-Tac-Toe!")
    print("Board positions are numbered 1-9 left to right.")

    while True:
        game.display()

        if current_player == PLAYER_HUMAN:
            move = get_human_move(game)
            game.make_move(move, PLAYER_HUMAN)
        else:
            print("AI thinking...")
            _, move = minimax(game, True)
            assert move is not None
            game.make_move(move, PLAYER_AI)

        winner = game.winner()
        if winner or game.is_full():
            game.display()
            if winner:
                print(f"{winner} wins!")
            else:
                print("It's a draw!")
            break

        current_player = PLAYER_AI if current_player == PLAYER_HUMAN else PLAYER_HUMAN


if __name__ == "__main__":
    main()
