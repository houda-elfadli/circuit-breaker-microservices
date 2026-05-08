class VectorClock:
    def __init__(self, node_id):
        self.node_id = node_id
        self.clock = {node_id: 0}

    def event(self):
        self.clock[self.node_id] += 1

    def send(self):
        # envoie une copie du clock
        return self.clock.copy()

    def receive(self, other_clock):
        # fusion des clocks
        for node, value in other_clock.items():
            if node not in self.clock:
                self.clock[node] = 0

            self.clock[node] = max(self.clock[node], value)

        # incrément seulement du node courant
        self.clock[self.node_id] += 1