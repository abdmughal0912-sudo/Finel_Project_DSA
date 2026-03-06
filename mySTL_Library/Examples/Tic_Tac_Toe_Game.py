import tkinter as tk
from tkinter import messagebox
import random

# ---------------------------- Game Class ---------------------------- #
class TicTacToeAI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe - AI Edition")
        self.root.geometry("450x550")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e1e")

        self.current_player = "X"  # Player always "X"
        self.ai_player = "O"
        self.board = [["" for _ in range(3)] for _ in range(3)]

        self.player_score = 0
        self.ai_score = 0
        self.draw_score = 0

        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        self.create_buttons()
        self.create_scoreboard()
        self.create_reset_button()

    # ---------------- Create Game Buttons ---------------- #
    def create_buttons(self):
        for i in range(3):
            for j in range(3):
                self.buttons[i][j] = tk.Button(
                    self.root,
                    text="",
                    font=("Helvetica", 32, "bold"),
                    width=5,
                    height=2,
                    bg="#2e2e2e",
                    fg="white",
                    activebackground="#444444",
                    activeforeground="white",
                    command=lambda row=i, col=j: self.player_move(row, col)
                )
                self.buttons[i][j].grid(row=i, column=j, padx=5, pady=5)

    # ---------------- Scoreboard ---------------- #
    def create_scoreboard(self):
        self.score_label = tk.Label(
            self.root,
            text=f"Player: {self.player_score}  AI: {self.ai_score}  Draws: {self.draw_score}",
            font=("Helvetica", 16, "bold"),
            bg="#1e1e1e",
            fg="white"
        )
        self.score_label.grid(row=3, column=0, columnspan=3, pady=10)

    # ---------------- Reset Button ---------------- #
    def create_reset_button(self):
        reset_btn = tk.Button(
            self.root,
            text="Reset Game",
            font=("Helvetica", 16, "bold"),
            bg="#ff5555",
            fg="white",
            activebackground="#ff8888",
            activeforeground="white",
            command=self.reset_board
        )
        reset_btn.grid(row=4, column=0, columnspan=3, sticky="we", padx=5, pady=10)

    # ---------------- Player Move ---------------- #
    def player_move(self, row, col):
        if self.buttons[row][col]["text"] == "" and not self.check_winner():
            self.buttons[row][col]["text"] = self.current_player
            self.board[row][col] = self.current_player
            if self.check_winner():
                self.player_score += 1
                messagebox.showinfo("Game Over", "Player wins!")
                self.update_scoreboard()
                self.disable_buttons()
            elif self.is_draw():
                self.draw_score += 1
                messagebox.showinfo("Game Over", "It's a Draw!")
                self.update_scoreboard()
            else:
                self.root.after(300, self.ai_move)  # AI plays after 0.3s

    # ---------------- AI Move (Minimax) ---------------- #
    def ai_move(self):
        best_score = -float("inf")
        move = None
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == "":
                    self.board[i][j] = self.ai_player
                    score = self.minimax(self.board, 0, False)
                    self.board[i][j] = ""
                    if score > best_score:
                        best_score = score
                        move = (i, j)
        if move:
            i, j = move
            self.buttons[i][j]["text"] = self.ai_player
            self.board[i][j] = self.ai_player
        if self.check_winner():
            self.ai_score += 1
            messagebox.showinfo("Game Over", "AI wins!")
            self.update_scoreboard()
            self.disable_buttons()
        elif self.is_draw():
            self.draw_score += 1
            messagebox.showinfo("Game Over", "It's a Draw!")
            self.update_scoreboard()

    # ---------------- Minimax Algorithm ---------------- #
    def minimax(self, board, depth, is_maximizing):
        winner = self.evaluate(board)
        if winner is not None:
            return winner

        if is_maximizing:
            best_score = -float("inf")
            for i in range(3):
                for j in range(3):
                    if board[i][j] == "":
                        board[i][j] = self.ai_player
                        score = self.minimax(board, depth + 1, False)
                        board[i][j] = ""
                        best_score = max(score, best_score)
            return best_score
        else:
            best_score = float("inf")
            for i in range(3):
                for j in range(3):
                    if board[i][j] == "":
                        board[i][j] = self.current_player
                        score = self.minimax(board, depth + 1, True)
                        board[i][j] = ""
                        best_score = min(score, best_score)
            return best_score

    # ---------------- Evaluate Board for Minimax ---------------- #
    def evaluate(self, board):
        # Rows, columns, diagonals
        lines = [
            # rows
            [board[0][0], board[0][1], board[0][2]],
            [board[1][0], board[1][1], board[1][2]],
            [board[2][0], board[2][1], board[2][2]],
            # columns
            [board[0][0], board[1][0], board[2][0]],
            [board[0][1], board[1][1], board[2][1]],
            [board[0][2], board[1][2], board[2][2]],
            # diagonals
            [board[0][0], board[1][1], board[2][2]],
            [board[0][2], board[1][1], board[2][0]],
        ]
        for line in lines:
            if line.count(self.ai_player) == 3:
                return 1
            elif line.count(self.current_player) == 3:
                return -1
        if all(cell != "" for row in board for cell in row):
            return 0
        return None

    # ---------------- Check Winner ---------------- #
    def check_winner(self):
        b = self.board
        for i in range(3):
            if b[i][0] == b[i][1] == b[i][2] != "":
                return True
        for i in range(3):
            if b[0][i] == b[1][i] == b[2][i] != "":
                return True
        if b[0][0] == b[1][1] == b[2][2] != "":
            return True
        if b[0][2] == b[1][1] == b[2][0] != "":
            return True
        return False

    # ---------------- Check Draw ---------------- #
    def is_draw(self):
        for row in self.board:
            if "" in row:
                return False
        return True

    # ---------------- Update Scoreboard ---------------- #
    def update_scoreboard(self):
        self.score_label.config(text=f"Player: {self.player_score}  AI: {self.ai_score}  Draws: {self.draw_score}")

    # ---------------- Disable Buttons ---------------- #
    def disable_buttons(self):
        for row in self.buttons:
            for button in row:
                button.config(state="disabled")

    # ---------------- Reset Board ---------------- #
    def reset_board(self):
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        for row in self.buttons:
            for button in row:
                button.config(text="", state="normal", bg="#2e2e2e")

# ---------------------------- Run the Game ---------------------------- #
if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToeAI(root)
    root.mainloop()