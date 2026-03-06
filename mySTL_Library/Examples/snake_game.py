import tkinter as tk
import random
from enum import Enum
from collections import deque

# Directions
class Direction(Enum):
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)
    RIGHT = (1, 0)

# Node class for LinkedList
class Node:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.next = None
        self.prev = None

# Snake class using Doubly Linked List
class Snake:
    def __init__(self, start_x, start_y):
        self.head = Node(start_x, start_y)
        self.tail = self.head
        self.length = 1
        self.direction = Direction.RIGHT
        
        # Add initial body segments
        for i in range(1, 3):
            self.add_segment(start_x - i, start_y)
    
    def add_segment(self, x, y):
        new_node = Node(x, y)
        self.tail.next = new_node
        new_node.prev = self.tail
        self.tail = new_node
        self.length += 1
    
    def move(self):
        new_x = self.head.x + self.direction.value[0]
        new_y = self.head.y + self.direction.value[1]
        
        new_head = Node(new_x, new_y)
        new_head.next = self.head
        self.head.prev = new_head
        self.head = new_head
        
        if self.length > 3:
            self.remove_tail()
        
        return new_head
    
    def remove_tail(self):
        if self.tail.prev:
            self.tail = self.tail.prev
            self.tail.next = None
        self.length -= 1
    
    def grow(self):
        self.length += 1
    
    def check_collision(self, grid_size):
        # Check wall collision
        if (self.head.x < 0 or self.head.x >= grid_size or
            self.head.y < 0 or self.head.y >= grid_size):
            return True
        
        # Check self collision
        current = self.head.next
        while current:
            if current.x == self.head.x and current.y == self.head.y:
                return True
            current = current.next
        
        return False
    
    def change_direction(self, new_direction):
        if (new_direction == Direction.UP and self.direction != Direction.DOWN) or \
           (new_direction == Direction.DOWN and self.direction != Direction.UP) or \
           (new_direction == Direction.LEFT and self.direction != Direction.RIGHT) or \
           (new_direction == Direction.RIGHT and self.direction != Direction.LEFT):
            self.direction = new_direction
            return True
        return False
    
    def get_positions(self):
        positions = []
        current = self.head
        while current:
            positions.append((current.x, current.y))
            current = current.next
        return positions

class SnakeGameGUI:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Snake Game with GUI Controls")
        self.window.configure(bg='#2c3e50')
        self.window.resizable(False, False)
        
        # Game constants
        self.GRID_SIZE = 20
        self.CELL_SIZE = 25
        self.BOARD_SIZE = self.GRID_SIZE * self.CELL_SIZE
        self.GAME_SPEED = 150  # milliseconds
        
        # Game state
        self.game_over = False
        self.paused = False
        self.score = 0
        
        # Create GUI elements
        self.create_widgets()
        
        # Initialize game
        self.reset_game()
        
        # Bind keyboard controls
        self.window.bind('<Key>', self.keyboard_control)
        self.window.focus_set()
        
        # Start game loop
        self.update()
        
    def create_widgets(self):
        # Main container
        main_frame = tk.Frame(self.window, bg='#2c3e50')
        main_frame.pack(padx=20, pady=20)
        
        # Title
        title_label = tk.Label(main_frame, text="SNAKE GAME", 
                               font=('Arial', 24, 'bold'),
                               fg='#ecf0f1', bg='#2c3e50')
        title_label.pack(pady=(0, 10))
        
        # Game board frame
        board_frame = tk.Frame(main_frame, bg='#34495e', padx=2, pady=2)
        board_frame.pack()
        
        # Canvas for game board
        self.canvas = tk.Canvas(board_frame, 
                                width=self.BOARD_SIZE, 
                                height=self.BOARD_SIZE,
                                bg='#2c3e50',
                                highlightthickness=0)
        self.canvas.pack()
        
        # Info frame
        info_frame = tk.Frame(main_frame, bg='#2c3e50')
        info_frame.pack(fill='x', pady=10)
        
        # Score
        self.score_label = tk.Label(info_frame, 
                                    text="Score: 0", 
                                    font=('Arial', 16, 'bold'),
                                    fg='#f1c40f', 
                                    bg='#2c3e50')
        self.score_label.pack(side='left')
        
        # Status
        self.status_label = tk.Label(info_frame, 
                                     text="Playing", 
                                     font=('Arial', 12),
                                     fg='#2ecc71', 
                                     bg='#2c3e50')
        self.status_label.pack(side='right')
        
        # Control buttons frame
        control_frame = tk.Frame(main_frame, bg='#2c3e50')
        control_frame.pack(pady=10)
        
        # Direction buttons frame
        dir_frame = tk.Frame(control_frame, bg='#2c3e50')
        dir_frame.pack()
        
        # Up button
        self.up_btn = tk.Button(dir_frame, 
                               text="▲", 
                               font=('Arial', 20, 'bold'),
                               width=4,
                               bg='#3498db',
                               fg='white',
                               activebackground='#2980b9',
                               activeforeground='white',
                               relief='flat',
                               command=lambda: self.button_control('up'))
        self.up_btn.grid(row=0, column=1, padx=2, pady=2)
        
        # Left button
        self.left_btn = tk.Button(dir_frame, 
                                 text="◀", 
                                 font=('Arial', 20, 'bold'),
                                 width=4,
                                 bg='#3498db',
                                 fg='white',
                                 activebackground='#2980b9',
                                 activeforeground='white',
                                 relief='flat',
                                 command=lambda: self.button_control('left'))
        self.left_btn.grid(row=1, column=0, padx=2, pady=2)
        
        # Down button
        self.down_btn = tk.Button(dir_frame, 
                                 text="▼", 
                                 font=('Arial', 20, 'bold'),
                                 width=4,
                                 bg='#3498db',
                                 fg='white',
                                 activebackground='#2980b9',
                                 activeforeground='white',
                                 relief='flat',
                                 command=lambda: self.button_control('down'))
        self.down_btn.grid(row=1, column=1, padx=2, pady=2)
        
        # Right button
        self.right_btn = tk.Button(dir_frame, 
                                  text="▶", 
                                  font=('Arial', 20, 'bold'),
                                  width=4,
                                  bg='#3498db',
                                  fg='white',
                                  activebackground='#2980b9',
                                  activeforeground='white',
                                  relief='flat',
                                  command=lambda: self.button_control('right'))
        self.right_btn.grid(row=1, column=2, padx=2, pady=2)
        
        # Game control buttons frame
        game_control_frame = tk.Frame(control_frame, bg='#2c3e50')
        game_control_frame.pack(pady=10)
        
        # Pause button
        self.pause_btn = tk.Button(game_control_frame, 
                                   text="Pause", 
                                   font=('Arial', 12, 'bold'),
                                   width=8,
                                   bg='#f39c12',
                                   fg='white',
                                   activebackground='#e67e22',
                                   activeforeground='white',
                                   relief='flat',
                                   command=self.toggle_pause)
        self.pause_btn.pack(side='left', padx=5)
        
        # Restart button
        self.restart_btn = tk.Button(game_control_frame, 
                                     text="Restart", 
                                     font=('Arial', 12, 'bold'),
                                     width=8,
                                     bg='#e74c3c',
                                     fg='white',
                                     activebackground='#c0392b',
                                     activeforeground='white',
                                     relief='flat',
                                     command=self.reset_game)
        self.restart_btn.pack(side='left', padx=5)
        
        # LinkedList info frame
        info_display_frame = tk.Frame(main_frame, bg='#34495e', padx=10, pady=10)
        info_display_frame.pack(fill='x', pady=10)
        
        # LinkedList info labels
        self.head_label = tk.Label(info_display_frame, 
                                   text="Head: (0,0)", 
                                   font=('Courier', 10),
                                   fg='#ecf0f1', 
                                   bg='#34495e')
        self.head_label.pack(anchor='w')
        
        self.tail_label = tk.Label(info_display_frame, 
                                   text="Tail: (0,0)", 
                                   font=('Courier', 10),
                                   fg='#ecf0f1', 
                                   bg='#34495e')
        self.tail_label.pack(anchor='w')
        
        self.length_label = tk.Label(info_display_frame, 
                                     text="Length: 3", 
                                     font=('Courier', 10),
                                     fg='#ecf0f1', 
                                     bg='#34495e')
        self.length_label.pack(anchor='w')
        
        # Instructions
        inst_frame = tk.Frame(main_frame, bg='#2c3e50')
        inst_frame.pack(pady=5)
        
        inst_text = "Use Arrow Keys or Buttons to move | P: Pause | R: Restart"
        inst_label = tk.Label(inst_frame, 
                             text=inst_text,
                             font=('Arial', 10),
                             fg='#bdc3c7', 
                             bg='#2c3e50')
        inst_label.pack()
    
    def reset_game(self):
        """Reset the game to initial state"""
        self.snake = Snake(self.GRID_SIZE // 2, self.GRID_SIZE // 2)
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        self.paused = False
        self.status_label.config(text="Playing", fg='#2ecc71')
        self.pause_btn.config(text="Pause")
        self.score_label.config(text="Score: 0")
        self.update_info_labels()
        self.draw_board()
    
    def generate_food(self):
        """Generate food at random position"""
        snake_positions = self.snake.get_positions()
        while True:
            x = random.randint(0, self.GRID_SIZE - 1)
            y = random.randint(0, self.GRID_SIZE - 1)
            if (x, y) not in snake_positions:
                return (x, y)
    
    def button_control(self, direction):
        """Handle button clicks for movement"""
        if self.game_over or self.paused:
            return
        
        dir_map = {
            'up': Direction.UP,
            'down': Direction.DOWN,
            'left': Direction.LEFT,
            'right': Direction.RIGHT
        }
        
        self.snake.change_direction(dir_map[direction])
        
        # Visual feedback for button press
        btn = getattr(self, f"{direction}_btn")
        original_bg = btn['bg']
        btn.config(bg='#1abc9c')
        self.window.after(100, lambda: btn.config(bg=original_bg))
    
    def keyboard_control(self, event):
        """Handle keyboard controls"""
        if self.game_over:
            if event.keysym == 'r' or event.keysym == 'R':
                self.reset_game()
            return
        
        if event.keysym == 'p' or event.keysym == 'P':
            self.toggle_pause()
            return
        
        if event.keysym == 'r' or event.keysym == 'R':
            self.reset_game()
            return
        
        if self.paused:
            return
        
        key_map = {
            'Up': Direction.UP,
            'Down': Direction.DOWN,
            'Left': Direction.LEFT,
            'Right': Direction.RIGHT
        }
        
        if event.keysym in key_map:
            self.snake.change_direction(key_map[event.keysym])
    
    def toggle_pause(self):
        """Toggle game pause state"""
        if not self.game_over:
            self.paused = not self.paused
            if self.paused:
                self.status_label.config(text="Paused", fg='#f39c12')
                self.pause_btn.config(text="Resume")
            else:
                self.status_label.config(text="Playing", fg='#2ecc71')
                self.pause_btn.config(text="Pause")
    
    def update_info_labels(self):
        """Update linked list information labels"""
        self.head_label.config(text=f"Head: ({self.snake.head.x}, {self.snake.head.y})")
        self.tail_label.config(text=f"Tail: ({self.snake.tail.x}, {self.snake.tail.y})")
        self.length_label.config(text=f"Length: {self.snake.length}")
    
    def draw_board(self):
        """Draw the game board"""
        self.canvas.delete("all")
        
        # Draw grid
        for i in range(self.GRID_SIZE):
            for j in range(self.GRID_SIZE):
                x1 = i * self.CELL_SIZE
                y1 = j * self.CELL_SIZE
                x2 = x1 + self.CELL_SIZE
                y2 = y1 + self.CELL_SIZE
                
                # Draw cell border
                self.canvas.create_rectangle(x1, y1, x2, y2, 
                                            outline='#34495e', 
                                            fill='#2c3c4c',
                                            width=1)
        
        # Draw snake
        positions = self.snake.get_positions()
        for i, (x, y) in enumerate(positions):
            x1 = x * self.CELL_SIZE + 2
            y1 = y * self.CELL_SIZE + 2
            x2 = x1 + self.CELL_SIZE - 4
            y2 = y1 + self.CELL_SIZE - 4
            
            # Snake color gradient
            if i == 0:  # Head
                color = '#27ae60'  # Darker green for head
            else:
                # Gradient based on position
                green_val = min(255, 150 + i * 10)
                color = f'#{0:02x}{green_val:02x}{0:02x}'
            
            self.canvas.create_oval(x1, y1, x2, y2, fill=color, outline='#2c3e50', width=2)
        
        # Draw food
        fx, fy = self.food
        x1 = fx * self.CELL_SIZE + 4
        y1 = fy * self.CELL_SIZE + 4
        x2 = x1 + self.CELL_SIZE - 8
        y2 = y1 + self.CELL_SIZE - 8
        
        # Draw apple
        self.canvas.create_oval(x1, y1, x2, y2, fill='#e74c3c', outline='#c0392b', width=2)
        self.canvas.create_line(x1 + 2, y1 - 2, x1 + 8, y1 - 8, fill='#27ae60', width=2)
        
        # Draw game over overlay
        if self.game_over:
            self.canvas.create_rectangle(0, self.BOARD_SIZE//2 - 30, 
                                        self.BOARD_SIZE, self.BOARD_SIZE//2 + 30,
                                        fill='#000000', stipple='gray50')
            self.canvas.create_text(self.BOARD_SIZE//2, self.BOARD_SIZE//2,
                                   text="GAME OVER", 
                                   fill='#e74c3c', 
                                   font=('Arial', 24, 'bold'))
        
        # Draw pause overlay
        elif self.paused:
            self.canvas.create_text(self.BOARD_SIZE//2, self.BOARD_SIZE//2,
                                   text="PAUSED", 
                                   fill='#f39c12', 
                                   font=('Arial', 24, 'bold'))
    
    def update(self):
        """Main game update loop"""
        if not self.game_over and not self.paused:
            # Move snake
            new_head = self.snake.move()
            
            # Check if food eaten
            if (new_head.x, new_head.y) == self.food:
                self.snake.grow()
                self.score += 10
                self.score_label.config(text=f"Score: {self.score}")
                self.food = self.generate_food()
            
            # Check collisions
            if self.snake.check_collision(self.GRID_SIZE):
                self.game_over = True
                self.status_label.config(text="Game Over", fg='#e74c3c')
            
            # Update info labels
            self.update_info_labels()
            
            # Redraw board
            self.draw_board()
        
        # Schedule next update
        self.window.after(self.GAME_SPEED, self.update)
    
    def run(self):
        """Start the game"""
        self.window.mainloop()

# Main execution
if __name__ == "__main__":
    game = SnakeGameGUI()
    game.run()