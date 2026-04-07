# agent/memory.py

class Memory:
    """
    A lightweight in‑process memory store for agentic workflows.
    Stores intermediate results like concepts, references, images, moodboards, etc.
    """

    def __init__(self):
        self.data = {}

    def store(self, key, value):
        """Store any object under a key."""
        self.data[key] = value

    def get(self, key):
        """Retrieve stored value by key."""
        return self.data.get(key)

    def all(self):
        """Return the entire memory dictionary (useful for debugging)."""
        return self.data