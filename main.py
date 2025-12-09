import pygame
import random
from tile import Tile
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

    def new(self):
        #create a group to hold the tile objects for drawing and updating
        self.object_group = pygame.sprite.Group()
        #create a 2d array which represents a completed game board
        self.completed_board = self.create_winning_board()
        #use the shuffle_board method to get a starting board state
        self.game_board = self.shuffle_board()
        #self.create_borders()
        self.create_tiles()

    def create_winning_board(self):
        #generate a 2d array where all the pieces are in the correct position for checking against
        completed_board = [[str(x + y * BOARD_SIZE) for x in range(1, BOARD_SIZE + 1)] for y in range(BOARD_SIZE)]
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
                if int(flattened_board[i]) == BOARD_SIZE ** 2:
                    blank_height = (i // BOARD_SIZE) + 1
                    continue
                for j in range(i+1, len(flattened_board)):
                    if int(flattened_board[j]) == BOARD_SIZE ** 2:
                        continue
                    elif int(flattened_board[i]) > int(flattened_board[j]):
                        inversions += 1
            if BOARD_SIZE % 2 == 0 and blank_height % 2 == inversions % 2:
                unsolvable = False
            elif BOARD_SIZE % 2 == 1 and inversions % 2 == 0:
                unsolvable = False
            
        #rebuild this shuffled list into a 2d list and return it
        shuffled_board = []
        for i in range(BOARD_SIZE):
            shuffled_board.append(flattened_board[i * BOARD_SIZE: i * BOARD_SIZE + BOARD_SIZE])
        return shuffled_board
    
    def create_tiles(self):
        #loop through the shuffled board state and create tile objects with the corresponding number passed in as text
        self.tile_list = []
        for row in range(len(self.game_board)):
            self.tile_list.append([])
            for col in range(len(self.game_board[row])):
                #create a tile with 'empty' as the text when you find the highest numbered item in the 2d array
                if self.game_board[row][col] == str(BOARD_SIZE**2):
                    self.tile_list[row].append(Tile(self, col, row, "empty"))
                else:
                    self.tile_list[row].append(Tile(self, col, row, str(self.game_board[row][col])))

    def check_and_move(self, clicked_object):
        x1 = clicked_object.x
        y1 = clicked_object.y
        for object in self.object_group:
            if (object.text == 'empty') and (((abs(x1 - object.x) == 1) and y1 == object.y) ^ ((abs(y1 - object.y) == 1) and x1 == object.x)):
                self.game_board[y1][x1], self.game_board[object.y][object.x] = str(BOARD_SIZE ** 2), clicked_object.text
                clicked_object.x, clicked_object.y = object.x, object.y
                object.x, object.y = x1, y1 

    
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
        for object in self.object_group:
            object.draw(self.screen)
        pygame.display.flip()

    #event checking
    def events(self):
        if self.game_board == self.completed_board:
            print("YOU WIN!!! AWESOME SHOW GREAT JOB!!")
            pygame.quit()
            quit(0)
        for event in pygame.event.get():
            #allow the player to quit the game by clicking the x
            if event.type == pygame.QUIT:
                pygame.quit()
                quit(0)
            #check for left mouse clicks over top of a tile and then call a function to check if that tile can move to the empty space
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_x, mouse_y = event.pos
                for object in self.object_group:
                    if object.mouse_over(mouse_x, mouse_y):
                        self.check_and_move(object)

game = Game()
while True:
    game.new()
    game.run()
