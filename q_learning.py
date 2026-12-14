import random


class QLearningAgent:
    def __init__(self, n_actions=6):
        self.n_actions = n_actions
        self.q_table = {}

    def _row(self, state):
        if state not in self.q_table:
            self.q_table[state] = [0.0] * self.n_actions
        return self.q_table[state]

    def choose_action(self, state, epsilon):
        if random.random() < epsilon:
            return random.randrange(self.n_actions)
        row = self._row(state)
        best = max(row)
        # random tie-break (important: unseen states are all zeros)
        return random.choice([a for a, v in enumerate(row) if v == best])

    def update(self, state, action, reward, next_state, done, alpha, gamma):
        row = self._row(state)
        target = reward if done else reward + gamma * max(self._row(next_state))
        row[action] += alpha * (target - row[action])
