import tkinter as tk
from tkinter import messagebox

from game_logic import GoGame, BOARD_SIZE, BLACK, WHITE
from ai import MinimaxAI


class GoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AI chơi cờ vây 9x9 - Minimax Alpha-Beta")
        self.root.resizable(False, False)

        self.game = GoGame()
        self.ai = MinimaxAI(self.game, depth=2)
        self.game_finished = False

        self.buttons = []
        self.status_var = tk.StringVar()
        self.score_var = tk.StringVar()

        self.status_var.set("Bạn là X. AI là O. Bạn đi trước.")
        self.score_var.set("Điểm người chơi: 0 | Điểm AI: 0")

        self.create_widgets()
        self.update_board()

    def create_widgets(self):
        title = tk.Label(
            self.root,
            text="CỜ VÂY 9x9 - AI MINIMAX ALPHA-BETA",
            font=("Arial", 16, "bold")
        )
        title.pack(pady=10)

        board_frame = tk.Frame(self.root)
        board_frame.pack()

        for i in range(BOARD_SIZE):
            row = []
            for j in range(BOARD_SIZE):
                btn = tk.Button(
                    board_frame,
                    text="",
                    width=4,
                    height=2,
                    font=("Arial", 14, "bold"),
                    command=lambda x=i, y=j: self.player_move(x, y)
                )
                btn.grid(row=i, column=j, padx=1, pady=1)
                row.append(btn)
            self.buttons.append(row)

        status = tk.Label(
            self.root,
            textvariable=self.status_var,
            font=("Arial", 11)
        )
        status.pack(pady=8)

        score = tk.Label(
            self.root,
            textvariable=self.score_var,
            font=("Arial", 11, "bold")
        )
        score.pack(pady=3)

        control_frame = tk.Frame(self.root)
        control_frame.pack(pady=8)

        reset_btn = tk.Button(
            control_frame,
            text="Chơi lại",
            width=12,
            command=self.reset_game
        )
        reset_btn.grid(row=0, column=0, padx=5)

        quit_btn = tk.Button(
            control_frame,
            text="Thoát",
            width=12,
            command=self.root.destroy
        )
        quit_btn.grid(row=0, column=1, padx=5)

    def update_board(self):
        black_score, white_score = self.game.calculate_score(self.game.board)
        self.score_var.set(f"Điểm người chơi: {black_score} | Điểm AI: {white_score}")

        for i in range(BOARD_SIZE):
            for j in range(BOARD_SIZE):
                value = self.game.board[i][j]
                btn = self.buttons[i][j]

                if value == BLACK:
                    btn.config(text="X", fg="black", bg="#d9ead3")
                elif value == WHITE:
                    btn.config(text="O", fg="blue", bg="#cfe2f3")
                else:
                    btn.config(text="", bg="#f5f5f5")

                if self.game_finished:
                    btn.config(state="disabled")
                else:
                    btn.config(state="normal")

    def check_game_over(self):
        if not self.game.is_game_over(self.game.board):
            return False

        self.game_finished = True
        winner, black_score, white_score = self.game.get_winner(self.game.board)

        if winner == BLACK:
            result = f"Bạn thắng! Điểm bạn: {black_score} - Điểm AI: {white_score}"
        elif winner == WHITE:
            result = f"AI thắng! Điểm bạn: {black_score} - Điểm AI: {white_score}"
        else:
            result = f"Hòa! Điểm bạn: {black_score} - Điểm AI: {white_score}"

        self.status_var.set(result)
        self.update_board()
        messagebox.showinfo("Kết thúc ván cờ", result)
        return True

    def player_move(self, x, y):
        if self.game_finished:
            return

        if not self.game.is_valid_move(self.game.board, x, y, BLACK):
            messagebox.showwarning("Nước đi sai", "Ô này không hợp lệ. Hãy chọn ô khác.")
            return

        self.game.board = self.game.make_move(self.game.board, x, y, BLACK)
        self.update_board()

        if self.check_game_over():
            return

        self.status_var.set("AI đang suy nghĩ...")
        self.root.after(300, self.ai_move)

    def ai_move(self):
        if self.game_finished:
            return

        move = self.ai.get_best_move(self.game.board)

        if move is None:
            self.status_var.set("AI bỏ lượt.")
            self.check_game_over()
            return

        x, y = move
        self.game.board = self.game.make_move(self.game.board, x, y, WHITE)
        self.update_board()

        if self.check_game_over():
            return

        self.status_var.set(f"AI vừa đánh tại dòng {x}, cột {y}. Đến lượt bạn.")

    def reset_game(self):
        self.game.reset()
        self.game_finished = False
        self.update_board()
        self.status_var.set("Đã chơi lại. Bạn là X. AI là O. Bạn đi trước.")


if __name__ == "__main__":
    root = tk.Tk()
    app = GoApp(root)
    root.mainloop()
