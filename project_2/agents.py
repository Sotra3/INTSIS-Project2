import random
import time


class Agent:
    ident = 0

    def __init__(self):
        self.id = Agent.ident
        Agent.ident += 1

    def get_chosen_action(self, state, max_depth):
        pass


class RandomAgent(Agent):
    def get_chosen_action(self, state, max_depth):
        time.sleep(0.5)
        actions = state.get_legal_actions()
        return actions[random.randint(0, len(actions) - 1)]


class GreedyAgent(Agent):
    def get_chosen_action(self, state, max_depth):
        time.sleep(0.5)
        actions = state.get_legal_actions()
        best_score, best_action = None, None
        for action in actions:
            new_state = state.generate_successor_state(action)
            score = new_state.get_score(state.get_on_move_chr())
            if (best_score is None and best_action is None) or score > best_score:
                best_action = action
                best_score = score
        return best_action

class MaxNAgent(Agent):
    def get_chosen_action(self, state, max_depth):
        time.sleep(0.5)
        actions = state.get_legal_actions()
        if not actions:
            return None

        current_player = state.get_on_move_chr()
        best_action = None
        best_value = None

        for action in actions:
            new_state = state.generate_successor_state(action)
            results = self.recursive(new_state, max_depth - 1)

            if best_value is None or results[current_player] > best_value[current_player]:
                best_value = results
                best_action = action

        return best_action

    def recursive(self, state, max_depth):
        if max_depth == 0 or state.is_goal_state():
            return state.get_scores()

        actions = state.get_legal_actions()
        if not actions:
            return state.get_scores()

        current_player = state.get_on_move_chr()
        best_scores = None

        for action in actions:
            new_state = state.generate_successor_state(action)
            results = self.recursive(new_state, max_depth - 1)

            if best_scores is None or results[current_player] > best_scores[current_player]:
                best_scores = results

        return best_scores

class MinimaxAgent(Agent):
    def get_chosen_action(self, state, max_depth):
        time.sleep(0.5)
        actions = state.get_legal_actions()
        if not actions:
            return None
        current_player = state.get_on_move_chr()
        best_action = None
        best_score = None

        for action in actions:
            new_state = state.generate_successor_state(action)
            result = self.recursive(new_state, max_depth - 1)
            if best_action is None:
                best_score = result
                best_action = action
            if current_player=='A':
                if result>best_score:
                    best_score = result
                    best_action = action
            elif current_player=='B':
                if result<best_score:
                    best_score = result
                    best_action = action
        return best_action

    def recursive(self, state, max_depth):
        if max_depth == 0 or state.is_goal_state():
            return state.get_score('A') - state.get_score('B')
        actions = state.get_legal_actions()
        if not actions:
            return state.get_score('A') - state.get_score('B')

        current_player = state.get_on_move_chr()
        best_score = None

        for action in actions:
            new_state = state.generate_successor_state(action)
            result = self.recursive(new_state, max_depth - 1)
            if best_score is None:
                best_score = result
            if current_player == 'A':
                if result > best_score:
                    best_score = result
            elif current_player == 'B':
                if result < best_score:
                    best_score = result
        return best_score

class MinimaxABAgent(Agent):
    def get_chosen_action(self, state, max_depth):
        time.sleep(0.5)
        actions = state.get_legal_actions()
        if not actions:
            return None
        current_player = state.get_on_move_chr()
        best_action = None
        best_score = None
        alpha = float('-inf')
        beta = float('inf')
        for action in actions:
            new_state = state.generate_successor_state(action)
            result = self.recursive(new_state, max_depth - 1,alpha,beta)
            if best_score is None:
                best_score = result
                best_action=action
            if current_player == 'A':
                if result > best_score:
                    best_score = result
                    best_action = action
                alpha = max(alpha, result)
            elif current_player == 'B':
                if result < best_score:
                    best_score = result
                    best_action = action
                beta = min(beta, result)
            if alpha >= beta: break
        return best_action

    def recursive(self, state, max_depth,alpha,beta):
        if max_depth == 0 or state.is_goal_state():
            return state.get_score('A') - state.get_score('B')
        actions = state.get_legal_actions()
        if not actions:
            return state.get_score('A') - state.get_score('B')

        current_player = state.get_on_move_chr()
        best_score = None
        for action in actions:
            new_state = state.generate_successor_state(action)
            result = self.recursive(new_state, max_depth - 1,alpha,beta)
            if best_score is None:
                best_score = result
            if current_player == 'A':
                if result > best_score:
                    best_score = result
                alpha = max(alpha, result)
            elif current_player == 'B':
                if result < best_score:
                    best_score = result
                beta = min(beta, result)
            if alpha >= beta: break
        return best_score

class NegamaxAgent(Agent):
    def get_chosen_action(self, state, max_depth):
        time.sleep(0.5)
        actions = state.get_legal_actions()
        if not actions:
            return None
        best_action = None
        best_score = None
        alpha = float('-inf')
        beta = float('inf')
        for action in actions:
            new_state = state.generate_successor_state(action)
            result = -self.recursive(new_state, max_depth - 1, -beta, -alpha)
            if best_score is None:
                best_score = result
                best_action = action
            if result > best_score:
                best_score = result
                best_action = action
            alpha = max(alpha, result)
            if alpha >= beta: break
        return best_action

    def recursive(self, state, max_depth, alpha, beta):
        if max_depth == 0 or state.is_goal_state():
            player = state.get_on_move_chr()
            if player == 'A':
                return state.get_score('A') - state.get_score('B')
            else:
                return state.get_score('B') - state.get_score('A')
        actions = state.get_legal_actions()
        if not actions:
            player = state.get_on_move_chr()
            if player == 'A':
                return state.get_score('A') - state.get_score('B')
            else:
                return state.get_score('B') - state.get_score('A')
        best_score = None
        for action in actions:
            new_state = state.generate_successor_state(action)
            result = -self.recursive(new_state, max_depth - 1, -beta, -alpha)
            if best_score is None:
                best_score = result
            if result > best_score:
                best_score = result
            alpha = max(alpha, result)
            if alpha >= beta: break
        return best_score