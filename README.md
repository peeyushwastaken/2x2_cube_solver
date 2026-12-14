# 2×2 Rubik's Cube Solver with Tabular Q-Learning

A reinforcement learning agent that learns to solve a scrambled 2×2 Rubik's cube using **tabular Q-learning**, with no neural networks and no built-in solving algorithm. The cube simulator, the RL environment and the Q-learning agent are all written from scratch in plain Python.

After training, the agent solves **over 99.5%** of scrambled cubes, including deep 20-move scrambles.

## Results

1,000 random scrambles per scramble length, with no exploration during testing (ε = 0):

| Scramble length | Solved | Success rate |
|---|---|---|
| 10 moves | 998 / 1000 | 99.8% |
| 12 moves | 998 / 1000 | 99.8% |
| 14 moves | 997 / 1000 | 99.7% |
| 16 moves | 997 / 1000 | 99.7% |
| 18 moves | 998 / 1000 | 99.8% |
| 20 moves | 996 / 1000 | 99.6% |

The agent was only ever trained on scrambles of up to 7 moves, yet it solves much deeper scrambles. Longer random scrambles don't push the cube further from solved without limit: every 2×2 position can be solved in at most 14 quarter turns. So with enough training, the Q-table covers most of the positions the agent can meet.

## How it works

### The cube (`cube.py`)
The cube is stored as 24 stickers (6 faces × 4 stickers). Each move is written as a set of 4-cycles: sticker positions that swap around in a loop when a face turns.

Only the **U, R and F** faces are turned, giving 6 actions: U, U', R, R', F, F'. On a 2×2 cube, turning the opposite face is equivalent to one of these moves plus a rotation of the whole cube, so three faces are enough to reach every position. This also keeps one corner fixed, so there is exactly one solved state, and it shrinks the state space to about 3.67 million positions, small enough for a table.

### Environment (`rubiks_env.py`)
- **State:** the 24 sticker colours, as a tuple
- **Actions:** the 6 moves, numbered 0–5
- **Reward:** +10 for solving the cube, −0.1 for every other move, which pushes the agent toward shorter solutions
- **Scrambling:** random legal moves that never immediately undo the previous one, retried if the scramble happens to leave the cube solved

### Agent (`q_learning.py`)
A Q-table stored as a dictionary that maps each state to 6 action values, with:
- **ε-greedy action selection**, with random tie-breaking among equally good moves, which matters because unseen states start with all values at zero
- the **Q-learning update**:

```
Q(s, a) ← Q(s, a) + α [ r + γ · max Q(s', a') − Q(s, a) ]
```

with only the reward as the target once the cube is solved.

### Training (`train.py`)
| Hyperparameter | Value |
|---|---|
| Episodes | 50,000,000 |
| Learning rate α | 0.3 |
| Discount factor γ | 0.95 |
| Exploration ε | 1.0 → 0.05, linear decay over the first 70% of training |
| Max moves per episode | 20 |
| Max scramble length | 7 |

**Curriculum learning:** the longest allowed scramble grows from 1 to 7 moves over the first 60% of training. Each episode picks a random length between 1 and the current maximum, so easy positions keep being practised while harder ones are introduced.

### Checking the simulator (`check_cube.py`)
Before any training, the cube simulator is tested on its own:
- every move returns the cube to solved after 4 repeats, and each move's inverse undoes it
- the sequence R U R' U', repeated 6 times, restores the cube, as it does on a real one
- a breadth-first search from the solved state finds 1, 6, 27, 120, 534, 2256 and 8969 positions at distances 0–6, matching the known counts for the 2×2 cube

## Project structure

| File | Purpose |
|---|---|
| `cube.py` | Cube representation and the 6 moves |
| `check_cube.py` | Tests that the simulator behaves like a real cube |
| `rubiks_env.py` | RL environment: state, actions, rewards, scrambling |
| `q_learning.py` | Q-learning agent: action selection and Q-table updates |
| `train.py` | Trains the agent and saves the Q-table to `q_table.pkl` |
| `test.py` | Tests the trained agent on 1,000 scrambles each of 10–20 moves |

## Running it

Requires only Python 3, with no external libraries.

```bash
# Check the cube simulator
python check_cube.py

# Train the agent (50M episodes; expect it to take a while)
python train.py

# Test the trained agent
python test.py
```

The trained Q-table (`q_table.pkl`, around 380 MB) is too large for the repository, so `train.py` must be run first to create it.

## Possible improvements

- Replace the Q-table with a neural network (Deep Q-Network) so the approach can scale to the 3×3 cube, whose state space is far too large for a table
- Use cube symmetries to treat equivalent positions as one state and shrink the table
- Combine the learned values with a search method such as Monte Carlo Tree Search
