import pickle
from rubiks_env import RubiksCubeEnv
from q_learning import QLearningAgent

with open("q_table.pkl", "rb") as f:
    q_table = pickle.load(f)

env = RubiksCubeEnv()
agent = QLearningAgent(env.n_actions)
agent.q_table = q_table

for scramble_length in [10,12,14,16,18,20]:
    env.scramble_length = scramble_length
    tests, successes, total_moves = 1000, 0, 0
    for _ in range(tests):
        state = env.reset()
        done, steps = False, 0
        while not done and steps < 30:
            action = agent.choose_action(state, epsilon=0)
            state, reward, done = env.step(action)
            steps += 1
        if done:
            successes += 1
            total_moves += steps
    print("\n-----------------------")
    print("Scramble length:", scramble_length)
    print("Tests:", tests)
    print("Solved:", successes)
    print("Success rate:", successes / tests * 100, "%")
    if successes:
        print("Average moves:", total_moves / successes)
