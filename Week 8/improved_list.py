import random

class ImprovedList:
    def __init__(self, lst=None):
        if lst is None:
            self.lst = []
        else:
            self.lst = lst

    def shuffle(self):
        random.shuffle(self.lst)

    def poprandom(self):
        if not self.lst:
            return None
        index = random.randint(0, len(self.lst) - 1)
        return self.lst.pop(index)
