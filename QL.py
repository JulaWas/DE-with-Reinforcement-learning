from DE import DE
from InOut import InOut
import numpy as np
import time


class QL:
    def __init__(self, algorithm, iterations=25, eps=0.08, gamma=0.1, beta=1):
        # Wybór algorytmu
        self.algorithm = algorithm

        # Wczytanie klasy wejścia-wyjścia
        self.io = InOut()

        # Parametry Q-Learning
        self.iterations = iterations
        self.eps = eps
        self.gamma = gamma
        self.beta = beta

        # Wczytanie stanu i tabeli Q
        self.state = self.getState()
        self.qtable = self.getQTable()

    def run(self):
        # Główna pętla działania Q-Learning
        for i in range(self.iterations):

            # Wybór akcji
            action = self.calculateAction()

            # Wykonanie akcji oraz wyznaczenie nagrody
            next_state, reward = self.algorithm.run(action)

            # Aktualizacja tabeli Q
            self.updateQTable(next_state, reward, action)

            # Aktualizacja stanu
            self.state = next_state
            print(self.state)

        # Zapis tabeli Q do pliku
        time.sleep(0.3)
        self.io.saveQTable(self.qtable)
        self.io.saveState(self.state)

    def getQTable(self):
        # Wczytanie tabeli Q z pliku
        qtable = self.io.readQTable()

        # Jeżeli nie ma zapisanej tabeli Q następuje jej inicjalizacja
        if qtable is None:
            actions = self.algorithm.numberOfActions()
            states = self.algorithm.numberOfStates()
            qtable = np.zeros((states, actions), np.int8)
        return qtable

    def getState(self):
        # Wczytanie stanu z pliku
        state = self.io.readState()

        # Jeżeli nie ma zapisanego stanu następuje jego inicjalizacja
        if state is None:
            state = self.algorithm.getFirstState()
        return state

    def calculateAction(self):
        # Strategia epsilon zachłanna
        # Z prawdopodobieństwem epsilon wybierana jest losowa akcja
        if np.random.uniform() < self.eps:
            action = self.algorithm.chooseRandomAction()
        # Z prawdopodobieństwem 1-epsilon wybierana jest akcja zachłanna
        else:
            max = np.amax(self.qtable[self.state])
            action = np.where(self.qtable[self.state] == max)
            action = action[0][0]
        return action

    def updateQTable(self, next_state, reward, action):
        # Aktualizacja tabeli Q, beta oznacza rozmiar kroku
        self.qtable[self.state][action] = (1-self.beta)*self.qtable[self.state][action]+self.beta*(reward + self.gamma * max(self.qtable[next_state]))
