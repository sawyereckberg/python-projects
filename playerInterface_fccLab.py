import random
from abc import ABC, abstractmethod

class Player(ABC):
    def __init__(self):
        self.moves = []
        self.position = (0, 0)
        self.path = [self.position]

    def make_move(self):
        move = random.choice(self.moves)
        move_x, move_y = move
        pos_x, pos_y = self.position

        self.position = (pos_x + move_x, pos_y + move_y)
        
        self.path.append(self.position)
        return self.position

    @abstractmethod    
    def level_up(self):
        pass

class Pawn(Player):
    def __init__(self):
        super().__init__()
        self.moves = [(0,1), (0,-1), (-1,0), (1,0)]

    def level_up(self):
        self.moves.append((1,1), (-1, 1), (-1, -1), (1, -1))


        



instance1 = Player()

print(instance1.make_move())
print(instance1.make_move())




