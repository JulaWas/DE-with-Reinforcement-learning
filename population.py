from random import choices, randint, random
import itertools
import random
import math
import numpy as np


class StateAction():
    def __init__(self, length=10):
        self.actionCombo = self.actionCombinations()
        self.actions = self.defineActions()
        self.length = length
        self.stateCombo = self.stateCombinations()
        self.states = self.defineStates()

    def getLength(self):
        return self.length

    def savePopulation(self, population):
        self.clearFile()
        with open(r'population.txt', 'w') as handle:
            for genome in population:
                for gene in genome:
                    handle.write("%.24f " % gene)
                handle.write("\n")

    def readPopulation(self):
        population = []
        try:
            with open(r'population.txt', 'r') as handle:
                for line in handle:
                    genome = line.split(" ")
                    genome = [float(gene) for gene in genome if gene.strip()]
                    population.append(genome)
                return population
        except FileNotFoundError:
            return None

    def clearFile(self):
        try:
            with open("population.txt", 'r+') as file:
                file.truncate(0)
        except FileNotFoundError:
            return 0

    # returns a list of lists of all possible combinations of parameters
    def actionCombinations(self):
        probability = np.arange(0, 1.05, 0.05).tolist()

        prob_scale = [[p, q] for p, q in itertools.permutations(probability, 2)]
        prob_scale += [[p, p] for p in probability]
        cros_prob_scale = []
        for i in range(2):
            for [p, q] in prob_scale:
                cros_prob_scale.append([i, p, q])

        pop_cros_prob_scale = []
        for k in range(300):
            for [c, p, q] in cros_prob_scale:
                pop_cros_prob_scale.append([k, i, round(p, 2), round(q, 2)])

        return pop_cros_prob_scale

    # returns dict of all possible list combinations under specified index
    def defineActions(self):
        actions = {}
        for index in range(0, len(self.actionCombo)):
            actions[index] = self.actionCombo[index]
        return actions

    # trzeba to ZAPISAC DO PLIKU!!!!!!!!!!!!!!!!!!
    
    def numberOfActions(self):
        return len(self.actions)

    def stateCombinations(self):
        dist_succ = []
        distance = np.arange(0, math.sqrt(self.length)+0.001, 0.001).tolist()
        success = np.arange(0, 100.1, 0.1).tolist()
        for i in distance:
            for j in success:
                dist_succ.append([round(i, 3), round(j, 1)])
        return dist_succ

    def defineStates(self):
        num_states = len(self.stateCombo)
        states = {}
        for index in range(0, num_states):
            states[index] = self.stateCombo[index]
        return states

    def numberOfStates(self):
        return len(self.states)

    def getState(self, state):
        return self.states[state]

    def readAction(self):
        pass

    def sendState(self):
        pass

    def calculateReward(self):
        pass


sas = StateAction()
print(sas.states[3167163])
