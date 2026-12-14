# 2x2 Rubik's Cube simulator (24 stickers)
#
# Faces:  U = White, D = Yellow, F = Green, B = Blue, L = Orange, R = Red
#
# Sticker numbering (same as the list below):
#   U: 0-3    D: 4-7    F: 8-11    B: 12-15    L: 16-19    R: 20-23
#
#   U face (seen from above, back edge on top)   F face (seen from the front)
#        B                                            U
#     0     1                                      8     9
#     2     3                                     10    11
#        F                                            D
#
# Only the U, R and F faces are turned. On a 2x2 cube, turning D is the same
# as turning U in the opposite direction (and so on for L and B), so three
# faces are enough. This also keeps one corner fixed, so the solved state is
# unique.
#
# Every move is a set of 4-cycles. A cycle (a, b, c, d) means:
#   the sticker at position a moves to b, b moves to c, c moves to d, d moves to a.

ACTION_NAMES = ["U", "U'", "R", "R'", "F", "F'"]
INVERSE = [1, 0, 3, 2, 5, 4]        # the inverse of each action

SOLVED = tuple("WWWW" "YYYY" "GGGG" "BBBB" "OOOO" "RRRR")


class Cube:
    def __init__(self):
        self.stickers = list(SOLVED)

    def _cycle(self, cycles, reverse=False):
        old = self.stickers[:]
        for cyc in cycles:
            if reverse:
                cyc = cyc[::-1]
            a, b, c, d = cyc
            self.stickers[b] = old[a]
            self.stickers[c] = old[b]
            self.stickers[d] = old[c]
            self.stickers[a] = old[d]

    # ---- U move: turn the top face ----
    U_CYCLES = [(0, 1, 3, 2),        # the 4 stickers on the U face
                (8, 16, 12, 20),     # top-left row of the side faces (F, L, B, R)
                (9, 17, 13, 21)]     # top-right row of the side faces

    # ---- R move: turn the right face ----
    R_CYCLES = [(20, 21, 23, 22),    # the 4 stickers on the R face
                (1, 14, 5, 9),       # stickers on the right-side edge (U, B, D, F)
                (3, 12, 7, 11)]

    # ---- F move: turn the front face ----
    F_CYCLES = [(8, 9, 11, 10),      # the 4 stickers on the F face
                (2, 20, 5, 19),      # stickers around the front face (U, R, D, L)
                (3, 22, 4, 17)]

    def move_u(self):        self._cycle(self.U_CYCLES)
    def move_u_prime(self):  self._cycle(self.U_CYCLES, reverse=True)
    def move_r(self):        self._cycle(self.R_CYCLES)
    def move_r_prime(self):  self._cycle(self.R_CYCLES, reverse=True)
    def move_f(self):        self._cycle(self.F_CYCLES)
    def move_f_prime(self):  self._cycle(self.F_CYCLES, reverse=True)

    def move(self, action):
        # action numbers: 0=U 1=U' 2=R 3=R' 4=F 5=F'
        if action == 0:   self.move_u()
        elif action == 1: self.move_u_prime()
        elif action == 2: self.move_r()
        elif action == 3: self.move_r_prime()
        elif action == 4: self.move_f()
        elif action == 5: self.move_f_prime()

    def is_solved(self):
        return tuple(self.stickers) == SOLVED

    def state(self):
        return tuple(self.stickers)
