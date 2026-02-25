import tkinter as tk
import random
import os

SIZE = 4
FONT = ("Arial", 25, "bold")

COLORS = {
    0: ("#808080", "#000000"),
    2: ("#ADD8E6", "#000000"),
    4: ("#ede0c8", "#000000"),
    8: ("#f2b179", "#f9f6f2"),
    16: ("#f59563", "#f9f6f2"),
    32: ("#f67c5f", "#f9f6f2"),
    64: ("#f65e3b", "#f9f6f2"),
    128: ("#edcf72", "#f9f6f2"),
    256: ("#edcc61", "#f9f6f2"),
    512: ("#edc850", "#f9f6f2"),
    1024: ("#edc53f", "#f9f6f2"),
    2048: ("#edc22e", "#f9f6f2"),
}

RECORD_FILE = "recorde.txt"

class Game2048:
    def __init__(self, root):
        self.root = root
        self.root.title("2048 - Exemplo")
        self.board = [[0]*SIZE for _ in range(SIZE)]
        self.cells = [[None]*SIZE for _ in range(SIZE)]
        self.score = 0
        self.high_score = self.load_recorde()

        # Frame com fundo preto
        self.frame = tk.Frame(root, bg="#000000")
        self.frame.pack(padx=10, pady=10)

        # Labels de score
        self.score_label = tk.Label(root, text=f"Pontuação: {self.score}",
                                    font=("Arial", 14, "bold"),
                                    bg="#000000", fg="white")
        self.score_label.pack()
        self.high_score_label = tk.Label(root, text=f"Recorde: {self.high_score}",
                                         font=("Arial", 14, "bold"),
                                         bg="#000000", fg="white")
        self.high_score_label.pack()

        # Criar células visuais
        for i in range(SIZE):
            for j in range(SIZE):
                cell = tk.Label(self.frame, text="", width=6, height=3,
                                font=FONT, bg="#cdc1b4", borderwidth=2, relief="ridge")
                cell.grid(row=i, column=j, padx=5, pady=5)
                self.cells[i][j] = cell

        self.add_number()
        self.add_number()
        self.update_board()

        # Bind de teclas
        self.root.bind("<Up>", lambda e: self.move("up"))
        self.root.bind("<Down>", lambda e: self.move("down"))
        self.root.bind("<Left>", lambda e: self.move("left"))
        self.root.bind("<Right>", lambda e: self.move("right"))

    def load_recorde(self):
        if os.path.exists(RECORD_FILE):
            with open(RECORD_FILE, "r") as f:
                try:
                    return int(f.read())
                except:
                    return 0
        return 0

    def save_recorde(self):
        with open(RECORD_FILE, "w") as f:
            f.write(str(self.high_score))

    def add_number(self):
        empty = [(i, j) for i in range(SIZE) for j in range(SIZE) if self.board[i][j] == 0]
        if not empty:
            return
        i, j = random.choice(empty)
        self.board[i][j] = random.choices([2, 4], weights=[0.9, 0.1])[0]

    def update_board(self):
        for i in range(SIZE):
            for j in range(SIZE):
                val = self.board[i][j]
                bg, fg = COLORS.get(val, ("#3c3a32", "#f9f6f2"))
                self.cells[i][j].config(text=str(val) if val != 0 else "", bg=bg, fg=fg)
        self.score_label.config(text=f"Pontuação: {self.score}")
        self.high_score_label.config(text=f"Recorde: {self.high_score}")

    def compress(self, line):
        new = [x for x in line if x != 0]
        i = 0
        while i < len(new)-1:
            if new[i] == new[i+1]:
                new[i] *= 2
                self.score += new[i]
                new.pop(i+1)
            i += 1
        return new + [0]*(SIZE - len(new))

    def move(self, direction):
        if direction == "left":
            new_board = [self.compress(row) for row in self.board]
        elif direction == "right":
            new_board = [list(reversed(self.compress(list(reversed(row))))) for row in self.board]
        elif direction == "up":
            trans = list(map(list, zip(*self.board)))
            trans = [self.compress(row) for row in trans]
            new_board = list(map(list, zip(*trans)))
        elif direction == "down":
            trans = list(map(list, zip(*self.board)))
            trans = [list(reversed(self.compress(list(reversed(row))))) for row in trans]
            new_board = list(map(list, zip(*trans)))
        else:
            return

        if new_board != self.board:
            self.board = new_board
            self.add_number()
            self.update_board()
            if not self.can_move():
                self.game_over()

    def can_move(self):
        for i in range(SIZE):
            for j in range(SIZE):
                if self.board[i][j] == 0:
                    return True
        for i in range(SIZE):
            for j in range(SIZE-1):
                if self.board[i][j] == self.board[i][j+1]:
                    return True
        for i in range(SIZE-1):
            for j in range(SIZE):
                if self.board[i][j] == self.board[i+1][j]:
                    return True
        return False

    def game_over(self):
        if self.score > self.high_score:
            self.high_score = self.score
            self.save_recorde()

        # Cria uma tela de mensagem sobreposta
        overlay = tk.Frame(self.root, bg="#000000")  # fundo preto
        overlay.place(relx=0.5, rely=0.5, anchor="center")

        msg_label = tk.Label(overlay,
                             text="VOCÊ PERDEU!",
                             font=("Arial", 40, "bold"),
                             bg="#000000", fg="blue")  # letras azuis
        msg_label.pack(pady=10)

        btn = tk.Button(overlay, text="Tentar novamente",
                        font=("Arial", 20, "bold"),
                        command=lambda: self.restart_game(overlay))
        btn.pack(pady=10)

        # Se não clicar, reinicia sozinho após 10 segundos
        self.root.after(10000, lambda: self.restart_game(overlay))

    def restart_game(self, overlay):
        overlay.destroy()
        self.score = 0
        self.board = [[0]*SIZE for _ in range(SIZE)]
        self.add_number()
        self.add_number()
        self.update_board()

def main():
    root = tk.Tk()
    Game2048(root)
    root.mainloop()

if __name__ == "__main__":
    main()
