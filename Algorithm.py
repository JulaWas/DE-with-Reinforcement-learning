from abc import ABC, abstractmethod


class Algorithm(ABC):

    @abstractmethod
    def run(self):
        pass
        # return next_state, reward

    @abstractmethod
    def numberOfStates(self):
        pass

    @abstractmethod
    def numberOfActions(self):
        pass

    @abstractmethod
    def chooseRandomAction(self):
        pass

    @abstractmethod
    def getFirstState(self):
        pass
