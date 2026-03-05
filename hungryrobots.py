"""Głodne roboty, autor Al Sweigart
"""

import random, sys 

# Deklaracja statłych:
WIDTH = 40          # (!) Spróbuj zmienić tę wartość na 70 lub 10.
HEIGHT = 20         # (!) Spróbuj zmienić tę wartość na 10.
NUM_ROBOTS = 10     # (!) Spróbuj zmienić tę wartość na 1 lub 30.
NUM_TELEPORTS = 2   # (!) Spróbuj zmienić tę wartość na 0 lub 9999.
NUM_DEAD_ROBOTS = 2 # (!) Spróbuj zmienić tę wartość na 0 lub 20.
NUM_WALLS = 100     # (!) Spróbuj zmienić tę wartość na 0 lub 300. 

EMPTY_SPACE = ' '   # (!) Spróbuj zmienić tę wartość na '.'.
PLAYER = '@'        # (!) Spróbuj zmienić tę wartość na 'R'.
ROBOT = 'R'         # (!) Spróbuj zmienić tę wartość na '@'.
DEAD_ROBOT = 'X'    # (!) Spróbuj zmienić tę wartość na 'R'.

#(!) Spróbuj zmienić tę wartość na '#' lub 'O', lub ''.
WALL = chr(9617)    

def main():
    print('''Głodne roboty, autor Al Sweigart.
          Jesteś uwięziony w labiryncie z głodnymi robotami! Nie wiesz, dlaczego 
          roboty muszą jeść, ale nie chcesz się tego dowiedzieć. Roboty są źle 
          zaprogramowane i będą się poruszać wprost na Ciebie, nawet jeśli blokuje 
          je ściana. Musisz tak mylić roboty, by na siebie wpadały (lub na zepsute 
          roboty) i by nie dać się złapać. Masz swoje własne urządzenie do 
          teleportacji, ale baterii wystarczy tylko na {} podróże. Pamiętaj, że 
          zarówno ty, jak i roboty możecie przeciskać się przez kąty utworzone 
          z dwóch ukośnych ścian!'''.format(NUM_TELEPORTS))
    
    input('Naciśnij Enter, by rozpocząć...')

    # Ustawienia nowej gry:
    board = getNewBoard()
    robots = addRobots(board)
    playerPosition = getRandomEmptySpace(board, robots)
    while True: # Pętla główna programu.
        displayBoard(board, robots, playerPosition)

        if len(robots) == 0:    # Sprawdź, czy gracz wygrał.
            print('Wszystkie roboty wpadły na siebie, a Ty przeżyłeś,')
            print('by opowiedzieć tę historię! Dobra robota')
            sys.exit()

def getNewBoard():
    """Zwraca słownik, który przedstawia planszę. Kluczami są krotki liczb całkowitych
    (x, y), które wskazują położenie na planszy. Wartości to:
    WALL, EMPTY_SPACE lub DEAD_ROBOT. Słownik ma również klucz 'teleports',
    gdzie zapisywane jest to, ile jeszcze razy gracz może wykonać teleportację. 
    Żyjące roboty są zapisywane osobno, poza słownikiem."""
    board = {'teleports':NUM_TELEPORTS}

    # Utwórz pustą planszę:
    for x in range(WIDTH):
        for y in range(HEIGHT):
            board[(x, y)] = EMPTY_SPACE

    # Dodaj ściany na brzegach planszy.
    for x in range(WIDTH):
        board[(x, 0)] = WALL            # Utwórz górną ścianę.
        board[(x, HEIGHT - 1)] = WALL   # Utwórz dolną ścianę.
    for y in range(HEIGHT):
        board[(0, y)] = WALL            # Utwórz lewą ścianę.
        board[(WIDTH - 1, y)] = WALL    # Utwórz prawą ścianę.

    # Dodaj losowe ściany:
    for i in range(NUM_WALLS):
        x, y = getRandomEmptySpace(board, [])
        board[(x, y)] = WALL 
    
    # Dodaj do planszy początkową liczbę zepsutych robotów:
    for i in range(NUM_DEAD_ROBOTS):
        x, y = getRandomEmptySpace(board, [])
        board[(x, y)] = DEAD_ROBOT
    return board

def getRandomEmptySpace(board, robots):
    """Zwraca krotkę liczb całkowitych (x, y) pustego miejsca na planszy."""
    while True:
        randomX = random.randint(1, WIDTH - 2)
        randoomY = random.randint(1, HEIGHT - 2)
        if isEmpty(randomX, randoomY, board, robots):
            break
    return (randomX, randoomY)

def isEmpty(x, y, board, robots):
    """Zwraca wartość True, jeśli miejsce o współrzędnych (x, y) jest puste 
    i nie ma tam robota."""
    return board[(x, y)] == EMPTY_SPACE and (x, y) not in robots

def addRobots(board):
    