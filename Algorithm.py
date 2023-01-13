from abc import ABC, abstractmethod


class Algorithm(ABC):

    @abstractmethod
    def run(self):
        pass

    @abstractmethod
    def numberOfStates(self):
        pass

    @abstractmethod
    def numberOfActions(self):
        pass

    @abstractmethod
    def chooseRandomAction(self):
        pass
