
import tkinter as tk
import colors as c
import random


class Game(tk.Frame):

    def __init__(self):
        tk.Frame.__init__(self)
        self.grid()
        self.master.title('2048')

        self.score_board = ScoreBoard(self)
        self.main_grid = Board(self)

        
        self.matrix = [
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0]
        ]

        self.game_finished = False

        self.start_game()
            

        self.master.bind("<Left>", self.left)
        self.master.bind("<Right>", self.right)
        self.master.bind("<Up>", self.up)
        self.master.bind("<Down>", self.down)

        self.mainloop()

    def start_game(self):
        self.add_new_cell()
        self.add_new_cell()

    
    def restart_game(self):

        self.game_finished = False

        self.matrix = [
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0]
        ]

        self.score_board.reset_score()

        if hasattr(self, "game_over_frame"):
            self.game_over_frame.destroy()
            del self.game_over_frame

        self.add_new_cell()
        self.add_new_cell()

        self.update_GUI()


    
    def game_over(self):

        message = None

        for row in range(4):
            for col in range(4):

                if self.matrix[row][col] == 2048:
                    message = "You Win!"
                    break

            if message is not None:
                break
    
        if message is None:

            freie_felder = False

            for row in range(4):
                for col in range(4):
                    if self.matrix[row][col] == 0:
                        freie_felder = True

        
            if not freie_felder:
                if not self.horizontal_move_exists():
                    if not self.vertical_move_exists():
                        message = "Game Over!"

    
        if message is not None:

            self.game_finished = True

            self.game_over_frame = tk.Frame(
                self.main_grid,
                bg="white",
                bd=3,
                relief="solid"
            )

            tk.Label(
                self.game_over_frame,
                text=message,
                font=("Arial", 25, "bold"),
                bg="white",
                fg="black"
            ).pack(padx=30, pady=20)

            self.game_over_frame.place(
                relx=0.5,
                rely=0.5,
                anchor="center"
            )


    
    def update_GUI(self):

        for row in range(4):
            for col in range(4):

                value = self.matrix[row][col]

                self.main_grid.configure_cell(row, col, value)

        self.score_board.configure()


    def add_new_cell(self):

        freie_felder = []

        for row in range(4):
            for col in range(4):
                if self.matrix[row][col] == 0:
                    freie_felder.append((row, col))

        if freie_felder:
            row, col = random.choice(freie_felder)
            value = random.choice([2, 4])

            self.matrix[row][col] = value

            self.main_grid.configure_cell(row, col, value)

    
    def stack(self):

        for i in range(4):
            neue_zeile = []

            for j in range(4):
                if self.matrix[i][j] != 0:
                    neue_zeile.append(self.matrix[i][j])

            while len(neue_zeile) < 4:
                neue_zeile.append(0)

            self.matrix[i] = neue_zeile


    
    def combine(self):

        for i in range(4):
            for j in range(3):

                if self.matrix[i][j] != 0:
                    if self.matrix[i][j] == self.matrix[i][j + 1]:

                        self.matrix[i][j] *= 2
                        self.matrix[i][j + 1] = 0

                        self.score_board.add_to_score(self.matrix[i][j])


    
    def reverse(self):

        for i in range(4):
            self.matrix[i].reverse()


    def transpose(self):

        self.matrix = [list(row) for row in zip(*self.matrix)]



    def left(self, event):

        if self.game_finished:
            return

        alte_matrix = [row[:] for row in self.matrix]

        self.stack()
        self.combine()
        self.stack()

        if self.matrix != alte_matrix:
            self.add_new_cell()

        self.update_GUI()
        self.game_over()


    
    def right(self, event):

        if self.game_finished:
            return

        alte_matrix = [row[:] for row in self.matrix]

        self.reverse()
        self.stack()
        self.combine()
        self.stack()
        self.reverse()

        if self.matrix != alte_matrix:
            self.add_new_cell()

        self.update_GUI()
        self.game_over()


    
    def up(self, event):

        if self.game_finished:
            return

        alte_matrix = [row[:] for row in self.matrix]

        self.transpose()
        self.stack()
        self.combine()
        self.stack()
        self.transpose()

        if self.matrix != alte_matrix:
            self.add_new_cell()

        self.update_GUI()
        self.game_over()


    
    def down(self, event):

        if self.game_finished:
            return

        alte_matrix = [row[:] for row in self.matrix]

        self.transpose()
        self.reverse()
        self.stack()
        self.combine()
        self.stack()
        self.reverse()
        self.transpose()

        if self.matrix != alte_matrix:
            self.add_new_cell()

        self.update_GUI()
        self.game_over()


    
    def horizontal_move_exists(self):

        for row in range(4):
            for col in range(3):

                if self.matrix[row][col] != 0:
                    if self.matrix[row][col] == self.matrix[row][col + 1]:
                        return True

        return False


    
    def vertical_move_exists(self):

        for row in range(3):
            for col in range(4):

                if self.matrix[row][col] != 0:
                    if self.matrix[row][col] == self.matrix[row + 1][col]:
                        return True

        return False



class Cell(tk.Frame):

    def __init__(self, parent, row, col):
        tk.Frame.__init__(self, parent)

        self.config(
            bg=c.EMPTY_CELL_COLOR,
            width=100,
            height=100
        )

        self.grid(row=row, column=col, padx=5, pady=5)

        self.number = tk.Label(
            self,
            bg=c.EMPTY_CELL_COLOR
        )

        self.number.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

    def configure(self, value):

        if value == 0:
            self.config(bg=c.EMPTY_CELL_COLOR)

            self.number.config(
                bg=c.EMPTY_CELL_COLOR,
                text=""
            )

        else:
            self.config(
                bg=c.CELL_COLORS[value]
            )

            self.number.config(
                bg=c.CELL_COLORS[value],
                fg=c.CELL_NUMBER_COLORS[value],
                font=c.CELL_NUMBER_FONTS[value],
                text=str(value)
            )


class Board(tk.Frame):

    def __init__(self, parent):
        tk.Frame.__init__(self, parent)

        self.config(
            bg=c.GRID_COLOR,
            bd=3,
            width=400,
            height=400
        )

        self.grid(row=1, column=0)

        self.cells = []

        for row in range(4):
            row_cells = []

            for col in range(4):
                cell = Cell(self, row, col)
                row_cells.append(cell)

            self.cells.append(row_cells)

    def configure_cell(self, row, col, value):
        self.cells[row][col].configure(value)



class ScoreBoard(tk.Frame):

    def __init__(self, parent):
        tk.Frame.__init__(self, parent)

        self.score = 0
        self.highscore = 0

        try:
            with open("highscore.txt", "r") as file:
                self.highscore = int(file.read())

        except FileNotFoundError:
            self.highscore = 0

        self.grid(row=0, column=0, pady=10)

        tk.Label(
            self,
            text="Score",
            font=c.SCORE_LABEL_FONT
        ).grid(row=0, column=0, padx=20)

        self.label = tk.Label(
            self,
            text=self.score,
            font=c.SCORE_FONT
        )
        self.label.grid(row=1, column=0, padx=20)


        tk.Label(
            self,
            text="Best",
            font=c.SCORE_LABEL_FONT
        ).grid(row=0, column=1, padx=20)

        self.highscore_label = tk.Label(
            self,
            text=self.highscore,
            font=c.SCORE_FONT
        )
        self.highscore_label.grid(row=1, column=1, padx=20)

        tk.Button(
            self,
            text="Restart",
            font=("Arial", 12),
            command=parent.restart_game
        ).grid(row=2, column=0, columnspan=2, pady=10)


    def add_to_score(self, plus):

        self.score += plus

        if self.score > self.highscore:

            self.highscore = self.score

            with open("highscore.txt", "w") as file:
                file.write(str(self.highscore))

        self.configure()


    def configure(self):

        self.label.config(text=self.score)

        self.highscore_label.config(
            text=self.highscore
        )


    def reset_score(self):

        self.score = 0
        self.configure()


if __name__ == "__main__":
    myGame = Game()
