from abc import ABC, abstractmethod

class home(ABC):

    @abstractmethod
    def money(self):
        pass

    @abstractmethod
    def work(self):
        pass    

class house(home):

    def money(self):
        print("more money")

    def work(self):
        print("hard work")


m = house()
m.money()
m.work()
