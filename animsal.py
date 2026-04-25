from abc import ABC
class animal(ABC):
    def move(self):
        pass
class humans(animal):
    def move(self):
        print("i can walk")
class snake(animal):
    def move(self):
        print("i can crwal")
h=humans()
h.move()
s=snake()
s.move()