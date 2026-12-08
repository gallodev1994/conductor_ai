class BaseAgent:
    def __init__(self, harness):
        self.harness = harness

    def run(self, prompt):
        return self.harness.run(prompt)