import pygame

from pygame.locals import (
    MOUSEBUTTONUP,
    K_ESCAPE,
    KEYDOWN,
    QUIT,
)

pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = SCREEN_WIDTH
SQUARE_SIZE = SCREEN_WIDTH/8
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('ChessGame')
Icon = pygame.image.load('sw0247pp.png')
pygame.display.set_icon(Icon)


class BoardSquare:
    def __init__(self, x_start, y_start, width_height, is_white):
        self.x_start = x_start
        self.y_start = y_start
        self.width_height = width_height
        self.is_white = is_white


class Piece(pygame.sprite.Sprite):  # don't know how to properly implement this? #TODO
    def __init__(self, x_start, y_start, width_height, colour):
        pygame.sprite.Sprite.__init__(self)
        if colour == "white":
            self.colour = [168, 20, 155]
        else:
            self.colour = [20, 168, 155]
        self.x_start = x_start
        self.y_start = y_start
        self.width_height = width_height


def calculate_coordinates(x_array, y_array, is_white):
    width_height = SQUARE_SIZE

    x_coordinate = x_array * width_height
    y_coordinate = y_array * width_height

    return BoardSquare(x_coordinate, y_coordinate, width_height, is_white)


def get_square_for_position(pos):
    for row in chess_board:
        if row[0].y_start < pos[1] < row[0].y_start + row[0].width_height:
            for square in row:
                if square.x_start < pos[0] < square.x_start + square.width_height:
                    # if piece on square, highlight square and show potential moves #TODO
                    print(square)
                    print(str(square.x_start) + ", " + str(square.y_start))
                    return square


chess_board = []
is_white = False
for y in range(8):
    chess_row = []
    is_white = not is_white
    for x in range(8):
        chess_row.append(calculate_coordinates(x, y, is_white))
        is_white = not is_white
    chess_board.append(chess_row)


for row in chess_board:
    for square in row:
        surf = pygame.Surface((square.width_height, square.width_height))

        if square.is_white:
            surf.fill((30, 150, 150))
        else:
            surf.fill((0, 0, 0))

        rect = surf.get_rect()
        screen.blit(surf, (square.x_start, square.y_start))
        pygame.display.flip()

for row in chess_board:
    for square in row:
        if square.y_start == SQUARE_SIZE*1:
            pawn = pygame.Surface(
                (square.width_height/2, square.width_height/2))
            pawn.fill((155, 168, 20))
            rect = surf.get_rect()
            screen.blit(
                pawn, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
            pygame.display.flip()

        elif square.y_start == SQUARE_SIZE*6:
            pawn = pygame.Surface(
                (square.width_height/2, square.width_height/2))
            pawn.fill((168, 20, 155))
            rect = surf.get_rect()
            screen.blit(
                pawn, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
            pygame.display.flip()

        elif int(square.y_start) == SCREEN_WIDTH-SQUARE_SIZE:
            if int(square.x_start) == 0:
                rook = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                rook.fill((168, 20, 155))
                rect = surf.get_rect()
                screen.blit(
                    rook, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE:
                knight = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                knight.fill((168, 20, 155))
                rect = surf.get_rect()
                screen.blit(
                    knight, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE*2:
                knight = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                knight.fill((168, 20, 155))
                rect = surf.get_rect()
                screen.blit(
                    knight, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE*3:
                king = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                king.fill((168, 20, 155))
                rect = surf.get_rect()
                screen.blit(
                    king, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE*4:
                Queen = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                Queen.fill((168, 20, 155))
                rect = surf.get_rect()
                screen.blit(
                    Queen, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE*5:
                knight = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                knight.fill((168, 20, 155))
                rect = surf.get_rect()
                screen.blit(
                    knight, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE*6:
                knight = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                knight.fill((168, 20, 155))
                rect = surf.get_rect()
                screen.blit(
                    knight, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE*7:
                rook = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                rook.fill((168, 20, 155))
                rect = surf.get_rect()
                screen.blit(
                    rook, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

        elif int(square.y_start) == 0:
            if int(square.x_start) == 0:
                rook = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                rook.fill((155, 168, 20))
                rect = surf.get_rect()
                screen.blit(
                    rook, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE:
                knight = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                knight.fill((155, 168, 20))
                rect = surf.get_rect()
                screen.blit(
                    knight, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE*2:
                knight = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                knight.fill((155, 168, 20))
                rect = surf.get_rect()
                screen.blit(
                    knight, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE*3:
                king = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                king.fill((155, 168, 20))
                rect = surf.get_rect()
                screen.blit(
                    king, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE*4:
                Queen = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                Queen.fill((155, 168, 20))
                rect = surf.get_rect()
                screen.blit(
                    Queen, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE*5:
                knight = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                knight.fill((155, 168, 20))
                rect = surf.get_rect()
                screen.blit(
                    knight, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE*6:
                knight = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                knight.fill((155, 168, 20))
                rect = surf.get_rect()
                screen.blit(
                    knight, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()

            elif int(square.x_start) == SQUARE_SIZE*7:
                rook = pygame.Surface(
                    (square.width_height/2, square.width_height/2))
                rook.fill((155, 168, 20))
                rect = surf.get_rect()
                screen.blit(
                    rook, (square.x_start+square.width_height/4, square.y_start+square.width_height/4))
                pygame.display.flip()


running = True

while running:
    for event in pygame.event.get():
        if event.type == KEYDOWN:
            if event.key == K_ESCAPE:
                running = False

        if event.type == MOUSEBUTTONUP:
            pos = pygame.mouse.get_pos()
            get_square_for_position(pos)
        elif event.type == QUIT:
            running = False
