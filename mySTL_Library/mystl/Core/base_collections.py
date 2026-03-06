class BaseCollection:
    def __init__(self):
        self.size = 0

    def __len__(self):
        return self.size

    def is_empty(self):
        return self.size == 0