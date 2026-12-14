import pickle, random
from rubiks_env import RubiksCubeEnv
from q_learning import QLearningAgent

random.seed(0)
env = RubiksCubeEnv()
agent = QLearningAgent(env.n_actions)

EPISODES   = 50000000
MAX_SCRAMBLE = 7
MAX_STEPS  = 20
ALPHA, GAMMA = 0.3, 0.95
EPS_START, EPS_END = 1.0, 0.05

solved_count = 0
for ep in range(EPISODES):
    frac = ep / EPISODES

    # curriculum: the hardest allowed scramble grows with training,
    # but each episode samples 1..current_max so easy cases keep being practised
    current_max = 1 + int(frac / 0.6 * (MAX_SCRAMBLE - 1)) if frac < 0.6 else MAX_SCRAMBLE
    env.scramble_length = random.randint(1, current_max)

    epsilon = max(EPS_END, EPS_START - frac / 0.7 * (EPS_START - EPS_END))

    state = env.reset()
    for _ in range(MAX_STEPS):
        action = agent.choose_action(state, epsilon)
        next_state, reward, done = env.step(action)
        agent.update(state, action, reward, next_state, done, ALPHA, GAMMA)
        state = next_state
        if done:
            solved_count += 1
            break

    if (ep + 1) % 50_000 == 0:
        print(f"episode {ep+1}  states={len(agent.q_table)}  eps={epsilon:.3f}")

print("Training complete! states learned:", len(agent.q_table))
with open("q_table.pkl", "wb") as f:
    pickle.dump(agent.q_table, f)
print("Q-table saved!")
