# Ben Raser

import tkinter as tk
import random
import time


class Game2048:
    def __init__(self, master):
        #  Creating the game board and game start position
        self.master = master
        self.game_over_flag = False
        self.score = 0
        self.moves = 0
        self.start_time = None  # Timer for the gamge
        self.master.title("2048!")

        #  Creating the 4 x 4 2D list
        self.grid_size = 4
        self.grid = []
        for i in range(self.grid_size):
            row = []
            for j in range(self.grid_size):
                row.append(0)
            self.grid.append(row)

        #  Create place holders for UI labels
        self.cells = []
        for i in range(self.grid_size):
            row_of_cells = []
            for j in range(self.grid_size):
                row_of_cells.append(None)
            self.cells.append(row_of_cells)

        #  Dictionary of colors
        self.colors = {
            0: "#FFFFFF", 2: "#FFFFEB", 4: "#FFFFD8",
            8: "#FFFFC4", 16: "#FFFFB0", 32: "#FFFF9C",
            64: "#FFFF88", 128: "#FFFF74", 256: "#FFFF60",
            512: "#FFFF4C", 1024: "#FFFF28", 2048: "#FFFF00"}

        self.setup_ui()
        self.generate_tile()
        self.generate_tile()
        self.update_ui()
        self.master.bind("<Key>", self.key_handler)


    def setup_ui(self):
        # Creates 4x4 grid - use tkinter labels
        frame = tk.Frame(self.master, bg="#bbada0", padx = 10, pady = 10)
        frame.pack()
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                cell = tk.Label(frame, text = "", width = 4, height = 2, 
                                font = ("Arial", 32, "bold"), 
                                bg = self.colors[0], fg = "#776e65", 
                                bd = 4, relief = "ridge", justify = "center")
                
                cell.grid(row = i, column = j, padx = 5, pady = 5)
                self.cells[i][j] = cell

        #  Formating for the message labels
        self.message_label = tk.Label(self.master, text = "", font = ("Arial", 32))
        self.message_label.pack(pady=5)


    def update_ui(self):
        #  Update current game state
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                current_value = self.grid[i][j]
                current_cell = self.cells[i][j]
                if current_value != 0:
                    display_text = str(current_value)
                else:
                    display_text = ""

                background_color = self.colors.get(current_value, "#E0E0DC")
                text_color = "#776e65"
                
                current_cell.config(text = display_text, 
                                    bg = background_color, 
                                    fg = text_color)


    def generate_tile(self):
        #  Adds a new tile at a random empty position
        empty_tiles = [] 
        for i in range(self.grid_size):
            for j in range(self.grid_size):
                if self.grid[i][j] == 0:
                    empty_tiles.append((i, j))
        if empty_tiles:
            i, j = random.choice(empty_tiles)
            self.grid[i][j] = random.choice([2] * 9 + [4])
            return True  # Tile was added
        return False  # No empty tiles
        
    
    def compress(self, row):
        #  Slides all non-zero values in a row to the left
        new_row = [i for i in row if i != 0]
        new_row += [0] * (4 - len(new_row))
        return new_row
        
    
    def merge(self, row):
        #  Merge matching numbers and update the score
        for i in range(3):  
            if row[i] != 0 and row[i] == row [i+1]:
                self.score += (row[1]*2)
                row[i] *= 2
                row[i + 1] = 0
        return row
                

    def move_left(self):
        #  Moves all tiles left, compress and merge
        moved = False
        new_grid = []
        for row in self.grid:
            compressed = self.compress(row)
            merged = self.merge(compressed)
            final = self.compress(merged)
            if final != row:
                moved = True
            new_grid.append(final)
        self.grid = new_grid
        return moved
        

    def move_right(self):
        #  Reverses rows, moves left, reverses rows back      
        moved = False
        new_grid = []
    
        for i in range(self.grid_size):
            row = self.grid[i][::-1]
            compressed = self.compress(row)
            merged = self.merge(compressed)
            final = self.compress(merged)
            final = final[::-1]

            if final != self.grid[i]:
                moved = True
            new_grid.append(final)
        self.grid = new_grid
        return moved
            
            
    def move_up(self):
        #  Looks at the columns as rows, works the same as move_left
        moved = False
        for j in range(self.grid_size):
            column = [self.grid[i][j] for i in range(self.grid_size)]
            compressed = self.compress(column)
            merged = self.merge(compressed)
            final = self.compress(merged)

            for i in range(self.grid_size):
                if self.grid[i][j] != final[i]:
                    moved = True
                self.grid[i][j] = final[i]
        return moved
            
    def move_down(self):
        #  Reverses columns, merges up, reverse back
        moved = False
        for j in range(self.grid_size):
            column = [self.grid[i][j] for i in range(self.grid_size)]
            column.reverse()
            compressed = self.compress(column)
            merged = self.merge(compressed)
            final = self.compress(merged)
            final.reverse()
            
            for i in range(self.grid_size):
                if [self.grid[i][j]] != final[i]:
                    moved = True
                self.grid[i][j] = final[i]
        return moved


    def key_handler(self, event):
        #  Takes user input and moves the board
        key = event.keysym
        if self.game_over_flag:
            return
        if key in("Up", "Down", "Left", "Right"):
            moved = False
        if key == "Up":
            moved = self.move_up()
        elif key == "Down":
            moved = self.move_down()
        elif key == "Left":
            moved = self.move_left()
        elif key == "Right":
            moved = self.move_right()
        if moved:
            self.moves +=1
            if self.start_time is None:
                self.start_time = time.time()  # Starts timer on first move
            self.generate_tile()
            self.update_ui()
            if self.check_game_over():
                self.game_over()
        

    def check_game_over(self):
        #  Checks if no possible moves
        for i in range(4):
            for j in range(4):
                if self.grid[i][j]== 0:
                    return False
                if j < 3 and self.grid[i][j] == self.grid[i][j+1]:
                    return False
                if i < 3 and self.grid[i][j] == self.grid[i+1][j]:
                    return False
        return True


    def game_over(self):
        #  Game over! update UI, print score
        if self.check_game_over():
            end_time = time.time()
            self.game_over_flag = True
            elapsed_time = (end_time - self.start_time)
            self.master.title("GAME OVER!")
            self.message_label.config(text=f"SCORE: {(self.score)}")
            print(f"Moves: {(self.moves)}")
            print(f"Final Score: {(self.score)}")
            print(f"Elapsed Time: {elapsed_time:.2f}")


if __name__ == "__main__":
    root = tk.Tk()
    game = Game2048(root)
    root.mainloop()