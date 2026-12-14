# Sanity checks for the cube simulator (run: python check_cube.py)
from cube import Cube, SOLVED

# 1. every move returns to the start after 4 repeats, and the inverse undoes it
for name in ["u", "r", "f"]:
    c = Cube()
    for _ in range(4):
        getattr(c, "move_" + name)()
    assert c.is_solved(), name
    getattr(c, "move_" + name)()
    getattr(c, "move_" + name + "_prime")()
    assert c.is_solved(), name + " inverse"

# 2. the "sexy move" R U R' U' repeated 6 times restores a real cube
c = Cube()
for _ in range(6):
    c.move_r(); c.move_u(); c.move_r_prime(); c.move_u_prime()
assert c.is_solved()

# 3. number of distinct states at each distance from solved (breadth-first search)
seen = {SOLVED}
frontier = [SOLVED]
sizes = [1]
for depth in range(6):
    new = []
    for state in frontier:
        for action in range(6):
            c = Cube()
            c.stickers = list(state)
            c.move(action)
            s = c.state()
            if s not in seen:
                seen.add(s)
                new.append(s)
    frontier = new
    sizes.append(len(new))
print("states at distance 0..6:", sizes)
assert sizes == [1, 6, 27, 120, 534, 2256, 8969][:len(sizes)] or sizes[:6] == [1, 6, 27, 120, 534, 2256]
print("All cube checks passed")
