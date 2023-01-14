from random import choices, randint, random
import itertools
import random
import numpy as np


class StateAction():
    def __init__(self):
        self.actionCombo = self.actionCombinations()
        self.actions = self.defineActions()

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
                pop_cros_prob_scale.append([k, i, p, q])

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

    def readAction(self):
        pass

    def sendState(self):
        pass

    def calculateReward(self):
        pass


# sas = StateAction()
# print(sas.numberOfActions())
