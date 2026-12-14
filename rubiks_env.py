import random
from cube import Cube, ACTION_NAMES, INVERSE


class RubiksCubeEnv:
    def __init__(self):
        self.cube = Cube()
        self.scramble_length = 3
        self.actions = ACTION_NAMES          # U U' R R' F F'
        self.n_actions = len(self.actions)

    def reset(self):
        # retry until the scramble does not leave the cube already solved
        while True:
            self.cube = Cube()
            last = None
            for _ in range(self.scramble_length):
                choices = [a for a in range(self.n_actions)
                           if last is None or a != INVERSE[last]]   # never undo previous move
                last = random.choice(choices)
                self.cube.move(last)
            if not self.cube.is_solved():
                return self.cube.state()

    def step(self, action):
        self.cube.move(action)
        if self.cube.is_solved():
            return self.cube.state(), 10.0, True
        return self.cube.state(), -0.1, False
