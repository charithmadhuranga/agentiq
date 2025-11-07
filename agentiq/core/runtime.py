class Runtime:
    def __init__(self):
        self.state = {}
        self.logs = []

    def record(self, agent_id, data):
        self.state[agent_id] = data
        self.logs.append((agent_id, data))
        print(f"[Runtime] {agent_id} -> {data}")

    def get_state(self):
        return self.state
