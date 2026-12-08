class StateMachine:

    def __init__(self, initial_state, allowed_states):
        self.allowed_states = set(allowed_states)
        if initial_state not in self.allowed_states:
            raise ValueError("Invalid initial state")

        self.current_state = initial_state
        self.history = [initial_state]

    def transition(self, new_state):
        if new_state not in self.allowed_states:
            raise ValueError(f"Invalid state: {new_state}")

        if new_state != self.current_state:
            self.current_state = new_state
            self.history.append(new_state)
            return True
        return False

    def get_state(self):
        return self.current_state

    def get_history(self):
        return self.history.copy()

    def has_state(self, state):
        return self.current_state == state




