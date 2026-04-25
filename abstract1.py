from abc import ABC
class a (ABC):
    def task(self):
        print("hello")
class b(a):
    def task(self):
        print("we are in side b class")
obj=b()
obj.task()