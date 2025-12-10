import pygame
import random
from tile import Tile
from button import Button
from constants import *

#Initialize Pygame
pygame.init()
pygame.font.init()

class Game:
    def __init__(self):
        #Set up the a default display surface and clock
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("TILED")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Courier New", 33)
        self.object_group = pygame.sprite.Group()
        self.game_state = 'menu'
        self.board_size = 4  # Default board size
        self.selected_size = 4  # Track which size button is selected

    def new(self):
        #create a group to hold the tile objects for drawing and updating
        self.object_group = pygame.sprite.Group()
        #create a 2d array which represents a completed game board
        self.completed_board = self.create_winning_board()
        #use the shuffle_board method to get a starting board state
        self.game_board = self.shuffle_board()
        self.create_tiles()
        self.game_state = 'playing'

    def create_winning_board(self):
        #generate a 2d array where all the pieces are in the correct position for checking against
        completed_board = [[str(x + y * self.board_size) for x in range(1, self.board_size + 1)] for y in range(self.board_size)]
        return completed_board

    def shuffle_board(self):
        #flatten the game board
        flattened_board = [item for sublist in self.completed_board for item in sublist]

        #shuffle the flattened board and then check if it is solvable or not.  If it isnt then reshuffle the board
        unsolvable = True
        while unsolvable:
            random.shuffle(flattened_board)
            inversions = 0
            blank_height = 0
            for i in range(len(flattened_board)):
                if int(flattened_board[i]) == self.board_size ** 2:
                    blank_height = (i // self.board_size) + 1
                    continue
                for j in range(i+1, len(flattened_board)):
                    if int(flattened_board[j]) == self.board_size ** 2:
                        continue
                    elif int(flattened_board[i]) > int(flattened_board[j]):
                        inversions += 1
            if self.board_size % 2 == 0 and blank_height % 2 == inversions % 2:
                unsolvable = False
            elif self.board_size % 2 == 1 and inversions % 2 == 0:
                unsolvable = False

        #rebuild this shuffled list into a 2d list and return it
        shuffled_board = []
        for i in range(self.board_size):
            shuffled_board.append(flattened_board[i * self.board_size: i * self.board_size + self.board_size])
        return shuffled_board

    def create_tiles(self):
        #Calculate offset to center the board on screen
        total_board_width = self.board_size * TILE_SIZE
        total_board_height = self.board_size * TILE_SIZE
        self.offset_x = (SCREEN_WIDTH - total_board_width) // 2
        self.offset_y = (SCREEN_HEIGHT - total_board_height) // 2

        #loop through the shuffled board state and create tile objects with the corresponding number passed in as text
        self.tile_list = []
        for row in range(len(self.game_board)):
            self.tile_list.append([])
            for col in range(len(self.game_board[row])):
                #create a tile with 'empty' as the text when you find the highest numbered item in the 2d array
                if self.game_board[row][col] == str(self.board_size**2):
                    self.tile_list[row].append(Tile(self, col, row, "empty"))
                else:
                    self.tile_list[row].append(Tile(self, col, row, str(self.game_board[row][col])))

    def check_and_move(self, clicked_object):
        x1 = clicked_object.x
        y1 = clicked_object.y
        for object in self.object_group:
            if hasattr(object, 'text') and (object.text == 'empty') and (((abs(x1 - object.x) == 1) and y1 == object.y) ^ ((abs(y1 - object.y) == 1) and x1 == object.x)):
                self.game_board[y1][x1], self.game_board[object.y][object.x] = str(self.board_size ** 2), clicked_object.text
                clicked_object.x, clicked_object.y = object.x, object.y
                object.x, object.y = x1, y1

    def new_menu(self):
        #Clear any existing objects and create menu buttons
        self.object_group = pygame.sprite.Group()
        self.game_state = 'menu'

        # Calculate button positions for centered layout
        button_width = 150
        button_height = 60
        spacing = 30
        total_width = (button_width * 3) + (spacing * 2)
        start_x = (SCREEN_WIDTH - total_width) // 2
        size_y = SCREEN_HEIGHT // 3

        # Create size selection buttons
        self.btn_3x3 = Button(self, start_x, size_y, button_width, button_height, "3 x 3")
        self.btn_4x4 = Button(self, start_x + button_width + spacing, size_y, button_width, button_height, "4 x 4")
        self.btn_5x5 = Button(self, start_x + (button_width + spacing) * 2, size_y, button_width, button_height, "5 x 5")

        # Store size buttons for easy access
        self.size_buttons = {
            3: self.btn_3x3,
            4: self.btn_4x4,
            5: self.btn_5x5
        }

        # Set default selection
        self.size_buttons[self.selected_size].selected = True

        # Create play button
        play_width = 200
        play_height = 80
        play_x = (SCREEN_WIDTH - play_width) // 2
        play_y = size_y + button_height + 80
        self.btn_play = Button(self, play_x, play_y, play_width, play_height, "PLAY", font_size=40)

    def run(self):
        #Game loop
        self.running = True

        while self.running:
            self.clock.tick(FPS)
            self.events()
            self.update()
            self.draw()

    def update(self):
        for object in self.object_group:
            object.update()

    def draw(self):
        self.screen.fill('azure4')

        # Draw title when in menu
        if self.game_state == 'menu':
            title_font = pygame.font.SysFont("Courier New", 60)
            title_surface = title_font.render("SLIDE PUZZLE", True, 'black')
            title_rect = title_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 6))
            self.screen.blit(title_surface, title_rect)

            # Draw instruction text
            inst_font = pygame.font.SysFont("Courier New", 24)
            inst_surface = inst_font.render("Select board size:", True, 'black')
            inst_rect = inst_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 - 40))
            self.screen.blit(inst_surface, inst_rect)

        for object in self.object_group:
            object.draw(self.screen)
        pygame.display.flip()

    #event checking
    def events(self):
        if self.game_state == 'playing' and self.game_board == self.completed_board:
            print("YOU WIN!!! AWESOME SHOW GREAT JOB!!")
            # Return to menu after winning
            self.new_menu()
            return

        for event in pygame.event.get():
            #allow the player to quit the game by clicking the x
            if event.type == pygame.QUIT:
                pygame.quit()
                quit(0)
            #check for left mouse clicks
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_x, mouse_y = event.pos

                if self.game_state == 'menu':
                    # Check size button clicks
                    for size, button in self.size_buttons.items():
                        if button.mouse_over(mouse_x, mouse_y):
                            # Deselect all size buttons
                            for btn in self.size_buttons.values():
                                btn.selected = False
                            # Select clicked button
                            button.selected = True
                            self.selected_size = size

                    # Check play button click
                    if self.btn_play.mouse_over(mouse_x, mouse_y):
                        self.board_size = self.selected_size
                        self.new()  # Start the game with selected size

                elif self.game_state == 'playing':
                    # Check tile clicks
                    for object in self.object_group:
                        if hasattr(object, 'x') and object.mouse_over(mouse_x, mouse_y):
                            self.check_and_move(object)


game = Game()
game.new_menu()
game.run()
